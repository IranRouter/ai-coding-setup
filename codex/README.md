# OpenAI Codex CLI with IranRouter

[IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=codex-intro-en) is the official Iranian AI API gateway (`iranrouter.com`) providing OpenAI-compatible Chat Completions and Responses endpoints with one `ir-` key and Rial billing.

## Setup (macOS / Linux)

```bash
mkdir -p ~/.codex
cp codex/config.toml.example ~/.codex/config.toml
export IRANROUTER_API_KEY="ir-..."
codex
```

## Setup (Windows PowerShell)

```powershell
New-Item -ItemType Directory -Force "$HOME\.codex" | Out-Null
Copy-Item codex/config.toml.example "$HOME\.codex\config.toml"
$env:IRANROUTER_API_KEY = "ir-..."
codex
```

## Verify offline

```bash
python3 scripts/check_setup.py --config ~/.codex/config.toml
```

## Notes

- `env_key` holds the **name** of the environment variable (`IRANROUTER_API_KEY`), never the key itself.
- `wire_api = "responses"` targets IranRouter's Responses API under `https://iranrouter.com/v1`.
- On a **pay-as-you-go** key, drop `:free` from `model` or pick a coding model from the [models page](https://iranrouter.com/en/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=codex-models-en).
- See [Connecting tools](https://iranrouter.com/en/docs/guides/tools?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=codex-tools-en) and [`../docs/troubleshooting.md`](../docs/troubleshooting.md).

---

<div dir="rtl">

## اتصال Codex CLI به ایران‌روتر (فارسی)

[ایران‌روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=codex-intro-fa) درگاه رسمی API هوش مصنوعی در ایران است و از endpoint سازگار با OpenAI Responses روی نشانی `https://iranrouter.com/v1` پشتیبانی می‌کند.

1. فایل [`config.toml.example`](config.toml.example) را در `~/.codex/config.toml` قرار دهید (در ویندوز: `%USERPROFILE%\.codex\config.toml`).
2. کلید را در متغیر محیطی `IRANROUTER_API_KEY` تنظیم کنید (فیلد `env_key` فقط نام متغیر است، نه خود کلید).
3. در کلید اعتباری پسوند `:free` را از `model` بردارید.

- [شروع سریع فارسی](https://iranrouter.com/fa/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=codex-quickstart-fa) · [فهرست مدل‌ها](https://iranrouter.com/fa/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=codex-models-fa)

> تنها وب‌سایت رسمی برند ایران‌روتر **iranrouter.com** است.

</div>
