<p align="center">
  <a href="https://iranrouter.github.io/ai-coding-setup/"><img src="./assets/icon.svg" alt="IranRouter AI Coding Setup" width="64" height="64"></a>
</p>

# IranRouter AI Coding Setup

Ready-to-use configuration templates, an offline diagnostic CLI, and a static browser config generator for connecting popular AI coding tools to [IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=readme-intro) — the official Iranian AI API gateway (`iranrouter.com`). One `ir-` key, Rial billing, no foreign card required.

| Tool | Base URL | Template / Guide |
|---|---|---|
| **Claude Code** | `https://iranrouter.com/anthropic` | [`claude-code/`](claude-code) (`settings.json.example`, `env.sh.example`) |
| **opencode** | `https://iranrouter.com/v1` | [`opencode/`](opencode) (`opencode.json.example`) |
| **OpenAI Codex CLI** | `https://iranrouter.com/v1` | [`codex/`](codex) (`config.toml.example`) |
| **Continue** | `https://iranrouter.com/v1` | [`continue/`](continue) (`config.yaml.example`) |
| **Cursor** | `https://iranrouter.com/v1` | [`cursor/`](cursor) (step-by-step guide) |
| **Cline** | `https://iranrouter.com/v1` | [`cline/`](cline) (step-by-step guide) |

## Additional guides

- [`docs/models-and-plans.md`](docs/models-and-plans.md) — Free plan (`:free`) vs pay-as-you-go IDs and budget-capped keys
- [`docs/troubleshooting.md`](docs/troubleshooting.md) — Fast fixes for `401`, `403 model_plan_only`, `403 model_not_in_free_tier`, `404`, and `429`
- [`site/index.html`](site/index.html) — Zero-dependency, offline static bilingual config generator (ready for GitHub Pages)

## Verify your setup (zero dependencies, offline by default)

[`scripts/check_setup.py`](scripts/check_setup.py) checks your environment variables, catches common URL mistakes (like appending `/v1` to Claude Code's `/anthropic` URL or `/chat/completions` to OpenAI-compatible URLs), and warns about accidentally hardcoded keys:

```bash
# Offline check (no network call)
python3 scripts/check_setup.py \
  --anthropic-base-url https://iranrouter.com/anthropic \
  --config opencode/opencode.json.example \
  --config codex/config.toml.example

# Optional read-only live check against GET /v1/models (zero tokens billed)
export IRANROUTER_API_KEY="ir-..."
python3 scripts/check_setup.py --live
```

## Free plan vs pay-as-you-go

- **Free plan:** use `deepseek/deepseek-v4-flash:free` (or check which models your key can access with `check_setup.py --live`).
- **Pay-as-you-go key:** drop `:free` (e.g. `deepseek/deepseek-v4-flash`), or pick any active model from the [models page](https://iranrouter.com/en/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=readme-models-en). Calling a `:free` ID on a pay-as-you-go key returns `403 model_plan_only`.

## Documentation & Related Repos

- [IranRouter Quickstart](https://iranrouter.com/en/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=readme-quickstart-en)
- [Connecting tools](https://iranrouter.com/en/docs/guides/tools?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=readme-tools-en)
- [Errors](https://iranrouter.com/en/docs/errors?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=readme-errors-en)
- [IranRouter API Examples (Python, Node, Go)](https://github.com/IranRouter/examples)

## Tests & CI

Default CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs **100% offline** with zero API cost: `gitleaks` secret scanning, `py_compile`, `unittest`, config template validation, YAML validation, and `ruff`.

```bash
python3 -m unittest discover -s tests -v
```

---

<div dir="rtl">

## تنظیم ابزارهای کدنویسی هوش مصنوعی با ایران روتر (فارسی)

این مخزن شامل فایل‌های تنظیمات آماده و یک اسکریپت بررسی آفلاین برای اتصال ابزارهای محبوب برنامه‌نویسی به [ایران روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=readme-intro-fa) است — بدون کارت ارزی، با پرداخت ریالی و فقط با یک کلید `ir-`.

| ابزار | آدرس پایه (`Base URL`) | پوشه |
|---|---|---|
| **Claude Code** | `https://iranrouter.com/anthropic` (بدون `/v1`) | [`claude-code/`](claude-code) |
| **opencode** | `https://iranrouter.com/v1` | [`opencode/`](opencode) |
| **Codex CLI** | `https://iranrouter.com/v1` | [`codex/`](codex) |
| **Continue** | `https://iranrouter.com/v1` | [`continue/`](continue) |
| **Cursor** | `https://iranrouter.com/v1` | [`cursor/`](cursor) |
| **Cline** | `https://iranrouter.com/v1` | [`cline/`](cline) |

### بررسی تنظیمات قبل از اجرا

```bash
python3 scripts/check_setup.py \
  --anthropic-base-url https://iranrouter.com/anthropic \
  --config opencode/opencode.json.example \
  --config codex/config.toml.example
```

- این اسکریپت به‌صورت پیش‌فرض **کاملاً آفلاین** کار می‌کند، خطاهای رایج آدرس پایه و کلیدهای هاردکدشده را شناسایی می‌کند و **هیچ هزینه‌ای** روی حساب شما ایجاد نمی‌کند.
- با گزینهٔ اختیاری `--live` می‌توانید فهرست مدل‌های قابل دسترس کلید خود را از `GET /v1/models` بگیرید (بدون مصرف توکن).

### مستندات، ابزارها و مخازن مرتبط

- [راهنمای مدل‌ها و پلن‌ها (`:free` در برابر اعتباری)](docs/models-and-plans.md)
- [عیب‌یابی خطاهای رایج (`401`, `403`, `404`, `429`)](docs/troubleshooting.md)
- [تولیدکنندهٔ آفلاین تنظیمات (آمادهٔ GitHub Pages)](site/index.html)
- [شروع سریع فارسی](https://iranrouter.com/fa/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=readme-quickstart-fa)
- [اتصال Claude Code (فارسی)](https://iranrouter.com/fa/docs/guides/tools/claude-code?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=readme-claude-code-fa)
- [نمونه‌کدهای API (Python، Node، Go)](https://github.com/IranRouter/examples)

تنها سایت رسمی برند ایران روتر **iranrouter.com** می‌باشد.

</div>

## Contributing & Security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
