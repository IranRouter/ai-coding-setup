"""Offline unit tests for scripts/check_setup.py and repository config templates."""

from __future__ import annotations

import io
import json
import re
import sys
import tempfile
import tomllib
import unittest
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_setup

REAL_KEY_PATTERN = re.compile(r"\bir-[A-Za-z0-9_-]{20,}\b")


class FakeHTTPResponse(io.BytesIO):
    def __init__(self, body: bytes, status: int = 200):
        super().__init__(body)
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()
        return False


class UrlValidationTests(unittest.TestCase):
    def test_valid_openai_base_url(self):
        issues = check_setup.validate_base_url(
            "https://iranrouter.com/v1",
            kind="openai",
        )
        self.assertEqual(issues, [])

    def test_openai_url_with_chat_completions_suffix_warns(self):
        issues = check_setup.validate_base_url(
            "https://iranrouter.com/v1/chat/completions",
            kind="openai",
        )
        self.assertTrue(any("chat/completions" in msg for msg in issues))

    def test_openai_url_missing_v1_warns(self):
        issues = check_setup.validate_base_url(
            "https://iranrouter.com",
            kind="openai",
        )
        self.assertTrue(any("/v1" in msg for msg in issues))

    def test_valid_anthropic_base_url(self):
        issues = check_setup.validate_base_url(
            "https://iranrouter.com/anthropic",
            kind="anthropic",
        )
        self.assertEqual(issues, [])

    def test_anthropic_url_with_v1_suffix_warns(self):
        issues = check_setup.validate_base_url(
            "https://iranrouter.com/anthropic/v1",
            kind="anthropic",
        )
        self.assertTrue(any("/v1" in msg for msg in issues))

    def test_anthropic_url_using_openai_path_warns(self):
        issues = check_setup.validate_base_url(
            "https://iranrouter.com/v1",
            kind="anthropic",
        )
        self.assertTrue(any("/anthropic" in msg for msg in issues))

    def test_rejects_insecure_http_non_loopback(self):
        issues = check_setup.validate_base_url(
            "http://iranrouter.com/v1",
            kind="openai",
        )
        self.assertTrue(any("HTTPS" in msg for msg in issues))

    def test_allows_loopback_http(self):
        for url in (
            "http://127.0.0.1:8080/v1",
            "http://localhost:8080/v1",
            "http://[::1]:8080/v1",
        ):
            self.assertEqual(check_setup.validate_base_url(url, kind="openai"), [])

    def test_rejects_embedded_credentials(self):
        issues = check_setup.validate_base_url(
            "https://user:pass@iranrouter.com/v1",
            kind="openai",
        )
        self.assertTrue(any("credentials" in msg for msg in issues))

    def test_rejects_unknown_kind(self):
        with self.assertRaises(ValueError):
            check_setup.validate_base_url("https://iranrouter.com/v1", kind="unknown")

    def test_rejects_control_chars_backslashes_and_query(self):
        self.assertTrue(check_setup.validate_base_url("https://iranrouter.com/v1\r\n", kind="openai"))
        self.assertTrue(check_setup.validate_base_url("https://iranrouter.com\\@evil.com/v1", kind="openai"))
        self.assertTrue(check_setup.validate_base_url("https://iranrouter.com/v1?x=1", kind="openai"))
        self.assertTrue(check_setup.validate_base_url("https://iranrouter.com/v1#frag", kind="openai"))

    def test_openai_url_with_models_suffix_warns(self):
        issues = check_setup.validate_base_url("https://iranrouter.com/v1/models", kind="openai")
        self.assertTrue(any("/models" in msg for msg in issues))

    def test_anthropic_url_with_v1_messages_suffix_warns(self):
        issues = check_setup.validate_base_url(
            "https://iranrouter.com/anthropic/v1/messages",
            kind="anthropic",
        )
        self.assertTrue(any("/v1" in msg for msg in issues))


class ApiKeyValidationTests(unittest.TestCase):
    def test_valid_key_format(self):
        self.assertEqual(check_setup.validate_api_key("ir-example-key-12345"), [])

    def test_missing_key(self):
        issues = check_setup.validate_api_key("")
        self.assertTrue(any("missing" in msg.lower() for msg in issues))

    def test_placeholder_key_detected(self):
        issues = check_setup.validate_api_key("ir-...")
        self.assertTrue(any("placeholder" in msg.lower() for msg in issues))

    def test_wrong_prefix_warns(self):
        issues = check_setup.validate_api_key("sk-not-iranrouter")
        self.assertTrue(any("ir-" in msg for msg in issues))

    def test_redact_never_exposes_secret(self):
        secret = "ir-very-secret-token-987654321"
        redacted = check_setup.redact_secret(secret)
        self.assertNotIn(secret, redacted)
        self.assertNotIn("987654321", redacted)

    def test_rejects_internal_whitespace_and_crlf(self):
        self.assertTrue(check_setup.validate_api_key("ir-abc def"))
        self.assertTrue(check_setup.validate_api_key("ir-abc\r\nX-Evil: 1"))


class ConfigFileValidationTests(unittest.TestCase):
    def test_flags_hardcoded_real_like_key_in_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "opencode.json"
            path.write_text(
                json.dumps(
                    {
                        "providers": {
                            "iranrouter": {
                                "settings": {
                                    "baseURL": "https://iranrouter.com/v1",
                                    "apiKey": "ir-abcdefghijklmnopqrstuvwxyz123456",
                                }
                            }
                        }
                    }
                ),
                encoding="utf-8",
            )
            issues = check_setup.validate_config_file(path)
            self.assertTrue(any("hardcoded" in msg.lower() for msg in issues))

    def test_rejects_malformed_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "broken.json"
            path.write_text("{not-json", encoding="utf-8")
            issues = check_setup.validate_config_file(path)
            self.assertTrue(any("json" in msg.lower() for msg in issues))

    def test_rejects_malformed_toml(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.toml"
            path.write_text("model = [unclosed", encoding="utf-8")
            issues = check_setup.validate_config_file(path)
            self.assertTrue(any("toml" in msg.lower() for msg in issues))

    def test_claude_settings_with_bad_anthropic_url_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "settings.json"
            path.write_text(
                json.dumps({"env": {"ANTHROPIC_BASE_URL": "https://iranrouter.com/v1"}}),
                encoding="utf-8",
            )
            issues = check_setup.validate_config_file(path)
            self.assertTrue(any("/anthropic" in msg for msg in issues))

    def test_codex_toml_with_bad_url_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.toml"
            path.write_text(
                '[model_providers.iranrouter]\nbase_url = "https://iranrouter.com/v1/chat/completions"\nenv_key = "IRANROUTER_API_KEY"\n',
                encoding="utf-8",
            )
            issues = check_setup.validate_config_file(path)
            self.assertTrue(any("chat/completions" in msg for msg in issues))

    def test_yaml_with_bad_apibase_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.yaml"
            path.write_text(
                "schema: v1\nmodels:\n  - apiBase: https://iranrouter.com/v1/chat/completions\n",
                encoding="utf-8",
            )
            issues = check_setup.validate_config_file(path)
            self.assertTrue(any("chat/completions" in msg for msg in issues))

    def test_env_sh_with_bad_anthropic_url_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "env.sh"
            path.write_text(
                'export ANTHROPIC_BASE_URL="https://iranrouter.com/v1"\n',
                encoding="utf-8",
            )
            issues = check_setup.validate_config_file(path)
            self.assertTrue(any("/anthropic" in msg for msg in issues))

    def test_rejects_binary_and_oversized_config_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            bin_path = Path(tmp) / "bad.json"
            bin_path.write_bytes(b"\xff\xfe\x00\x00")
            issues = check_setup.validate_config_file(bin_path)
            self.assertTrue(any("utf-8" in msg.lower() for msg in issues))

            big_path = Path(tmp) / "big.json"
            big_path.write_bytes(b" " * (check_setup.MAX_CONFIG_BYTES + 10))
            big_issues = check_setup.validate_config_file(big_path)
            self.assertTrue(any("size" in msg.lower() for msg in big_issues))


class LiveCheckTests(unittest.TestCase):
    def test_fetch_models_parses_sorted_unique_ids(self):
        payload = json.dumps({"data": [{"id": "z/m"}, {"id": "a/m"}, {"id": "a/m"}]}).encode()

        def fake_opener(req, timeout):
            self.assertEqual(req.full_url, "https://iranrouter.com/v1/models")
            self.assertEqual(req.get_header("Authorization"), "Bearer ir-unit-key")
            self.assertGreater(timeout, 0)
            return FakeHTTPResponse(payload)

        ids = check_setup.fetch_models(
            base_url="https://iranrouter.com/v1",
            api_key="ir-unit-key",
            opener=fake_opener,
        )
        self.assertEqual(ids, ["a/m", "z/m"])

    def test_fetch_models_rejects_oversized_response(self):
        huge = b'{"data":[{"id":"' + (b"x" * (check_setup.MAX_RESPONSE_BYTES + 128)) + b'"}]}'

        def fake_opener(_req, _timeout):
            return FakeHTTPResponse(huge)

        with self.assertRaises(ValueError):
            check_setup.fetch_models(
                base_url="https://iranrouter.com/v1",
                api_key="ir-unit-key",
                opener=fake_opener,
            )

    def test_fetch_models_rejects_insecure_url(self):
        with self.assertRaises(ValueError):
            check_setup.fetch_models(
                base_url="http://iranrouter.com/v1",
                api_key="ir-unit-key",
            )

    def test_redirect_handler_blocks_https_downgrade(self):
        handler = check_setup.SafeRedirectHandler()
        req = urllib.request.Request(
            "https://iranrouter.com/v1/models",
            headers={"Authorization": "Bearer ir-x"},
            method="GET",
        )
        with self.assertRaises(ValueError):
            handler.redirect_request(req, None, 302, "Found", {}, "http://iranrouter.com/v1/models")

    def test_redirect_handler_strips_auth_cross_origin(self):
        handler = check_setup.SafeRedirectHandler()
        req = urllib.request.Request(
            "https://iranrouter.com/v1/models",
            headers={"Authorization": "Bearer ir-secret", "Accept": "application/json"},
            method="GET",
        )
        new_req = handler.redirect_request(
            req,
            None,
            302,
            "Found",
            {},
            "https://other.example.com/v1/models",
        )
        self.assertIsNotNone(new_req)
        self.assertIsNone(new_req.get_header("Authorization"))
        self.assertNotIn("Authorization", new_req.unredirected_hdrs)

    def test_redirect_handler_strips_lowercase_authorization(self):
        handler = check_setup.SafeRedirectHandler()
        req = urllib.request.Request(
            "https://iranrouter.com/v1/models",
            method="GET",
        )
        req.headers["authorization"] = "Bearer ir-secret"
        new_req = handler.redirect_request(
            req,
            None,
            302,
            "Found",
            {},
            "https://other.example.com/v1/models",
        )
        self.assertIsNotNone(new_req)
        self.assertFalse(any(k.lower() == "authorization" for k in new_req.headers))
        self.assertFalse(any(k.lower() == "authorization" for k in new_req.unredirected_hdrs))

    def test_fetch_models_rejects_unexpected_schema(self):
        def fake_opener(_req, _timeout):
            return FakeHTTPResponse(b'{"data":"oops"}')

        with self.assertRaises(TypeError):
            check_setup.fetch_models(
                base_url="https://iranrouter.com/v1",
                api_key="ir-unit-key",
                opener=fake_opener,
            )

    def test_explain_http_errors(self):
        self.assertIn("401", check_setup.explain_http_error(401))
        self.assertIn(":free", check_setup.explain_http_error(403))
        self.assertIn("429", check_setup.explain_http_error(429))


class TemplateIntegrityTests(unittest.TestCase):
    def test_claude_settings_template_valid(self):
        path = REPO_ROOT / "claude-code" / "settings.json.example"
        self.assertEqual(check_setup.validate_config_file(path), [])
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["env"]["ANTHROPIC_BASE_URL"], "https://iranrouter.com/anthropic")

    def test_opencode_template_valid(self):
        path = REPO_ROOT / "opencode" / "opencode.json.example"
        self.assertEqual(check_setup.validate_config_file(path), [])
        data = json.loads(path.read_text(encoding="utf-8"))
        provider = data["providers"]["iranrouter"]
        self.assertEqual(provider["settings"]["baseURL"], "https://iranrouter.com/v1")
        self.assertEqual(provider["env"], ["IRANROUTER_API_KEY"])
        self.assertNotIn("apiKey", provider["settings"])

    def test_codex_template_valid(self):
        path = REPO_ROOT / "codex" / "config.toml.example"
        self.assertEqual(check_setup.validate_config_file(path), [])
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        provider = data["model_providers"]["iranrouter"]
        self.assertEqual(provider["base_url"], "https://iranrouter.com/v1")
        self.assertEqual(provider["env_key"], "IRANROUTER_API_KEY")
        self.assertEqual(provider["wire_api"], "responses")

    def test_continue_template_uses_secret_placeholder(self):
        path = REPO_ROOT / "continue" / "config.yaml.example"
        self.assertEqual(check_setup.validate_config_file(path), [])
        text = path.read_text(encoding="utf-8")
        self.assertIn("schema: v1", text)
        self.assertIn("https://iranrouter.com/v1", text)
        self.assertIn("${{ secrets.IRANROUTER_API_KEY }}", text)

    def test_claude_env_template_valid(self):
        path = REPO_ROOT / "claude-code" / "env.sh.example"
        self.assertEqual(check_setup.validate_config_file(path), [])

    def test_static_pages_generator_security_and_brand(self):
        path = REPO_ROOT / "site" / "index.html"
        html = path.read_text(encoding="utf-8")
        self.assertIn("Content-Security-Policy", html)
        self.assertIn("Vazirmatn", html)
        self.assertTrue((REPO_ROOT / "site" / "fonts" / "Vazirmatn-Variable.woff2").is_file())
        self.assertIn("https://iranrouter.com/v1", html)
        self.assertIn("https://iranrouter.com/anthropic", html)
        self.assertIn("iranrouter.com", html)
        self.assertNotIn("innerHTML", html)
        self.assertNotIn("document.write", html)
        self.assertNotIn("eval(", html)

    def test_no_template_or_doc_contains_real_like_api_key(self):
        for path in REPO_ROOT.rglob("*"):
            if (
                ".git" in path.parts
                or "__pycache__" in path.parts
                or path.is_dir()
                or path.suffix == ".pyc"
                or path.name in {"test_check_setup.py", ".gitleaks.toml"}
            ):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            self.assertIsNone(
                REAL_KEY_PATTERN.search(text),
                f"Potential real API key found in {path}",
            )

    def test_persian_brand_spelling_uses_plain_space(self):
        bad_brand = re.compile("ایران[\u200c\u200d\u200e\u200f]+روتر|ایرانروتر")
        for path in REPO_ROOT.rglob("*"):
            if (
                ".git" in path.parts
                or "__pycache__" in path.parts
                or path.is_dir()
                or path.suffix == ".pyc"
                or path.name == "test_check_setup.py"
            ):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            self.assertIsNone(
                bad_brand.search(text),
                f"Use 'ایران روتر' with a regular space in {path}",
            )


if __name__ == "__main__":
    unittest.main()
