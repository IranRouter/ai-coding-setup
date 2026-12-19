#!/usr/bin/env python3
"""Zero-dependency setup checker for connecting AI coding tools to IranRouter.

Offline by default: validates environment variables, base URLs, and local
config files without sending any network request. Pass --live to test
GET /v1/models (read-only, zero token cost).
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import os
import re
import sys
import tomllib
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

OFFICIAL_OPENAI_BASE_URL = "https://iranrouter.com/v1"
OFFICIAL_ANTHROPIC_BASE_URL = "https://iranrouter.com/anthropic"
DEFAULT_TIMEOUT_SECONDS = 20.0
MAX_RESPONSE_BYTES = 2 << 20  # 2 MiB
MAX_CONFIG_BYTES = 1 << 20  # 1 MiB

HARDCODED_KEY_RE = re.compile(r"\bir-[A-Za-z0-9_-]{20,}\b")
PLACEHOLDER_KEYS = {"ir-...", "ir-your-key-here", "ir-your-api-key"}
ENV_LINE_RE = re.compile(
    r"^\s*(?:export\s+)?(ANTHROPIC_BASE_URL|OPENAI_BASE_URL|IRANROUTER_BASE_URL)\s*=\s*[\"']?([^\"'#\r\n]+?)[\"']?\s*$"
)
YAML_APIBASE_RE = re.compile(r"^\s*(?:-\s+)?apiBase\s*:\s*[\"']?([^\"'#\r\n]+?)[\"']?\s*$")
CONTROL_CHAR_RE = re.compile(r"[\x00-\x1f\x7f]")


def _is_loopback(hostname: str | None) -> bool:
    if not hostname:
        return False
    if hostname.lower() == "localhost":
        return True
    try:
        return ipaddress.ip_address(hostname).is_loopback
    except ValueError:
        return False


def redact_secret(value: str) -> str:
    """Return a safe redacted representation without exposing secret characters."""
    if not value:
        return "<empty>"
    if value.startswith("ir-"):
        return "ir-[REDACTED]"
    return "[REDACTED]"


def validate_api_key(api_key: str) -> list[str]:
    """Validate IRANROUTER_API_KEY presence and format without leaking it."""
    if CONTROL_CHAR_RE.search(api_key):
        return ["IRANROUTER_API_KEY contains invalid control characters or newlines."]
    key = api_key.strip()
    if not key:
        return ["IRANROUTER_API_KEY is missing. Export it before launching your tool."]
    if any(ch.isspace() for ch in key):
        return ["IRANROUTER_API_KEY must not contain internal whitespace."]
    if key.lower() in PLACEHOLDER_KEYS:
        return ["IRANROUTER_API_KEY still contains a placeholder value."]
    if not key.startswith("ir-"):
        return ["IRANROUTER_API_KEY should start with 'ir-'."]
    return []


def validate_base_url(raw_url: str, kind: str = "openai") -> list[str]:
    """Validate an OpenAI-compatible or Anthropic-compatible IranRouter base URL."""
    if kind not in {"openai", "anthropic"}:
        raise ValueError(f"Unsupported base URL kind: {kind!r}")

    if CONTROL_CHAR_RE.search(raw_url):
        return [f"Invalid {kind} base URL: contains control characters or newlines."]

    issues: list[str] = []
    trimmed = raw_url.strip()
    if not trimmed:
        return [f"Missing {kind} base URL."]
    if "\\" in trimmed:
        return [f"Invalid {kind} base URL: backslashes are not allowed."]

    parsed = urlparse(trimmed)
    if not parsed.netloc:
        return [f"Invalid {kind} base URL: missing host."]
    if parsed.username or parsed.password:
        issues.append(f"Invalid {kind} base URL: embedded credentials are not allowed.")
    if parsed.query or parsed.fragment:
        issues.append(f"Invalid {kind} base URL: remove query parameters and fragments.")

    scheme = parsed.scheme.lower()
    if scheme == "http" and not _is_loopback(parsed.hostname):
        issues.append(f"Insecure {kind} base URL: use HTTPS (HTTP is only allowed for loopback hosts).")
    elif scheme not in {"http", "https"}:
        issues.append(f"Invalid {kind} base URL: must use HTTPS.")

    path = parsed.path.rstrip("/")
    if kind == "openai":
        if path.endswith("/chat/completions") or path.endswith("/responses") or path.endswith("/models"):
            issues.append(
                "OpenAI base URL should stop at /v1 (remove /chat/completions, /responses, or /models)."
            )
        elif path.endswith("/anthropic"):
            issues.append(
                "OpenAI-compatible tools must use https://iranrouter.com/v1, not /anthropic."
            )
        elif not path.endswith("/v1"):
            issues.append("OpenAI base URL should end with /v1 (e.g. https://iranrouter.com/v1).")
    elif kind == "anthropic":
        if path.endswith("/v1") or path.endswith("/v1/messages"):
            issues.append(
                "Anthropic base URL must stop at /anthropic without /v1 (Claude Code appends /v1/messages)."
            )
        elif not path.endswith("/anthropic"):
            issues.append(
                "Claude Code and Anthropic SDKs must use https://iranrouter.com/anthropic."
            )

    return issues


def _inspect_config_object(data: Any, path: Path) -> list[str]:
    issues: list[str] = []
    if not isinstance(data, dict):
        return issues

    env_block = data.get("env")
    if isinstance(env_block, dict):
        anthropic_url = env_block.get("ANTHROPIC_BASE_URL")
        if isinstance(anthropic_url, str) and anthropic_url.strip():
            issues.extend(
                f"{path.name}: {msg}"
                for msg in validate_base_url(anthropic_url, kind="anthropic")
            )
        openai_url = env_block.get("OPENAI_BASE_URL") or env_block.get("IRANROUTER_BASE_URL")
        if isinstance(openai_url, str) and openai_url.strip():
            issues.extend(
                f"{path.name}: {msg}"
                for msg in validate_base_url(openai_url, kind="openai")
            )

    providers = data.get("providers")
    if isinstance(providers, dict):
        for name, cfg in providers.items():
            if not isinstance(cfg, dict):
                continue
            settings = cfg.get("settings")
            if isinstance(settings, dict):
                base_url = settings.get("baseURL")
                if isinstance(base_url, str) and base_url.strip():
                    issues.extend(
                        f"{path.name} (provider {name}): {msg}"
                        for msg in validate_base_url(base_url, kind="openai")
                    )

    model_providers = data.get("model_providers")
    if isinstance(model_providers, dict):
        for name, cfg in model_providers.items():
            if not isinstance(cfg, dict):
                continue
            base_url = cfg.get("base_url")
            if isinstance(base_url, str) and base_url.strip():
                issues.extend(
                    f"{path.name} (model_provider {name}): {msg}"
                    for msg in validate_base_url(base_url, kind="openai")
                )

    return issues


def _inspect_yaml_text(text: str, path: Path) -> list[str]:
    issues: list[str] = []
    for line in text.splitlines():
        if line.lstrip().startswith("#"):
            continue
        match = YAML_APIBASE_RE.match(line)
        if match:
            issues.extend(
                f"{path.name}: {msg}"
                for msg in validate_base_url(match.group(1), kind="openai")
            )
    return issues


def _inspect_env_text(text: str, path: Path) -> list[str]:
    issues: list[str] = []
    for line in text.splitlines():
        if line.lstrip().startswith("#"):
            continue
        match = ENV_LINE_RE.match(line)
        if not match:
            continue
        var_name, value = match.group(1), match.group(2)
        kind = "anthropic" if var_name == "ANTHROPIC_BASE_URL" else "openai"
        issues.extend(
            f"{path.name} ({var_name}): {msg}"
            for msg in validate_base_url(value, kind=kind)
        )
    return issues


def validate_config_file(path: Path) -> list[str]:
    """Validate a JSON, TOML, YAML, or shell/env coding-tool config file offline."""
    if not path.is_file():
        return [f"Config file not found: {path}"]

    size = path.stat().st_size
    if size > MAX_CONFIG_BYTES:
        return [f"{path.name}: file exceeds maximum allowed size ({MAX_CONFIG_BYTES} bytes)."]

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [f"{path.name}: file is not valid UTF-8 text."]

    issues: list[str] = []

    if HARDCODED_KEY_RE.search(text):
        issues.append(
            f"{path.name}: potential hardcoded API key detected; use an environment variable instead."
        )

    suffixes = "".join(path.suffixes).lower()
    name_lower = path.name.lower()
    if suffixes.endswith((".json", ".json.example")):
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            return [*issues, f"{path.name}: invalid JSON ({exc.msg})."]
        issues.extend(_inspect_config_object(data, path))
    elif suffixes.endswith((".toml", ".toml.example")):
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError as exc:
            return [*issues, f"{path.name}: invalid TOML ({exc})."]
        issues.extend(_inspect_config_object(data, path))
    elif suffixes.endswith((".yaml", ".yml", ".yaml.example", ".yml.example")):
        issues.extend(_inspect_yaml_text(text, path))
    elif suffixes.endswith((".sh", ".sh.example", ".env", ".env.example")) or name_lower.startswith(".env"):
        issues.extend(_inspect_env_text(text, path))

    return issues


class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Block HTTPS->HTTP downgrades and strip Authorization on cross-origin redirects."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        old_parsed = urlparse(req.full_url)
        new_parsed = urlparse(newurl)
        if old_parsed.scheme.lower() == "https" and new_parsed.scheme.lower() != "https":
            raise ValueError("Refusing insecure HTTPS-to-HTTP redirect.")

        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is None:
            return None
        if old_parsed.netloc.lower() != new_parsed.netloc.lower():
            for key in [k for k in redirected.headers if k.lower() == "authorization"]:
                redirected.headers.pop(key, None)
            for key in [k for k in redirected.unredirected_hdrs if k.lower() == "authorization"]:
                redirected.unredirected_hdrs.pop(key, None)
        return redirected


def explain_http_error(status_code: int) -> str:
    """Return a user-friendly troubleshooting hint for common IranRouter HTTP errors."""
    if status_code == 401:
        return "HTTP 401: API key is invalid or revoked. Create a new ir- key in the IranRouter dashboard."
    if status_code == 403:
        return (
            "HTTP 403: Forbidden. Check whether the model matches your plan "
            "(free keys use :free; pay-as-you-go keys omit :free)."
        )
    if status_code == 429:
        return "HTTP 429: Rate limit or budget cap reached. Check Usage and key limits in your dashboard."
    return f"HTTP {status_code}: Unexpected API error."


def fetch_models(
    base_url: str,
    api_key: str,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    opener=None,
) -> list[str]:
    """Query GET /models (read-only, zero token cost) and return sorted unique IDs."""
    url_issues = validate_base_url(base_url, kind="openai")
    if url_issues:
        raise ValueError("; ".join(url_issues))
    key_issues = validate_api_key(api_key)
    if key_issues:
        raise ValueError("; ".join(key_issues))

    models_url = f"{base_url.strip().rstrip('/')}/models"
    req = urllib.request.Request(
        models_url,
        headers={
            "Authorization": f"Bearer {api_key.strip()}",
            "Accept": "application/json",
        },
        method="GET",
    )

    if opener is None:
        safe_opener = urllib.request.build_opener(SafeRedirectHandler())

        def _default_open(request, req_timeout):
            return safe_opener.open(request, timeout=req_timeout)

        opener = _default_open

    try:
        with opener(req, timeout) as resp:
            body = resp.read(MAX_RESPONSE_BYTES + 1)
    except urllib.error.HTTPError as exc:
        raise ValueError(explain_http_error(exc.code)) from exc

    if len(body) > MAX_RESPONSE_BYTES:
        raise ValueError("Response exceeded maximum allowed size.")

    payload = json.loads(body.decode("utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("data"), list):
        raise ValueError("Unexpected /models response format: expected a JSON object with a 'data' list.")
    ids = {
        item["id"]
        for item in payload["data"]
        if isinstance(item, dict) and isinstance(item.get("id"), str) and item["id"]
    }
    return sorted(ids)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate IranRouter environment variables and AI coding tool configs.",
    )
    parser.add_argument(
        "--config",
        type=Path,
        action="append",
        default=[],
        help="Path to a JSON, TOML, YAML, or env/shell config file to validate offline (repeatable).",
    )
    parser.add_argument(
        "--openai-base-url",
        default=os.environ.get("IRANROUTER_BASE_URL", OFFICIAL_OPENAI_BASE_URL),
        help=f"OpenAI-compatible base URL to check (default: {OFFICIAL_OPENAI_BASE_URL}).",
    )
    parser.add_argument(
        "--anthropic-base-url",
        default=os.environ.get("ANTHROPIC_BASE_URL", ""),
        help="Optional Anthropic base URL to check (e.g. ANTHROPIC_BASE_URL).",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="Opt-in read-only GET /v1/models check using IRANROUTER_API_KEY (no tokens billed).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    issues: list[str] = []

    api_key = os.environ.get("IRANROUTER_API_KEY", "")
    if args.live or api_key:
        issues.extend(validate_api_key(api_key))

    issues.extend(validate_base_url(args.openai_base_url, kind="openai"))
    if args.anthropic_base_url:
        issues.extend(validate_base_url(args.anthropic_base_url, kind="anthropic"))

    for cfg_path in args.config:
        issues.extend(validate_config_file(cfg_path))

    if issues:
        for issue in issues:
            print(f"[FAIL] {issue}", file=sys.stderr)
        return 1

    print(f"[OK] OpenAI base URL: {args.openai_base_url.strip().rstrip('/')}")
    if args.anthropic_base_url:
        print(f"[OK] Anthropic base URL: {args.anthropic_base_url.strip().rstrip('/')}")
    if api_key:
        print(f"[OK] IRANROUTER_API_KEY: {redact_secret(api_key)}")
    for cfg_path in args.config:
        print(f"[OK] Config file: {cfg_path}")

    if args.live:
        try:
            models = fetch_models(args.openai_base_url, api_key)
        except (OSError, ValueError, urllib.error.HTTPError, json.JSONDecodeError) as exc:
            print(f"[FAIL] Live /models check failed: {exc}", file=sys.stderr)
            return 1
        print(f"[OK] Live /models check returned {len(models)} accessible model(s).")
        for model_id in models[:10]:
            print(f"  - {model_id}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
