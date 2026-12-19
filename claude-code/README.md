# Claude Code with IranRouter

[IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=claude-code-intro-en) is the official Iranian AI API gateway (`iranrouter.com`) that lets you connect to Claude, GPT, Gemini, DeepSeek, and 570+ models using a single `ir-` API key and Rial billing — no foreign credit card required.

Claude Code speaks the Anthropic Messages protocol, so it must use **`https://iranrouter.com/anthropic`** (not `/v1`).

## macOS / Linux (Shell)

Copy [`env.sh.example`](env.sh.example) to `env.sh`, lock down permissions, replace `ir-...` with your key, and load it:

```bash
cp claude-code/env.sh.example claude-code/env.sh
chmod 600 claude-code/env.sh
source claude-code/env.sh
claude
```

## Windows (PowerShell)

```powershell
$env:ANTHROPIC_BASE_URL = "https://iranrouter.com/anthropic"
$env:ANTHROPIC_API_KEY = "ir-..."
$env:ANTHROPIC_MODEL = "anthropic/claude-sonnet-4.6"
claude
```

## Option 2: `settings.json`

Merge [`settings.json.example`](settings.json.example) into `~/.claude/settings.json` and export `ANTHROPIC_API_KEY="ir-..."` in your shell profile (avoid storing real keys inside JSON files).

## Verify offline before running

```bash
python3 scripts/check_setup.py \
  --anthropic-base-url https://iranrouter.com/anthropic \
  --config claude-code/settings.json.example
```

## Important notes

- Do **not** append `/v1` — Claude Code appends `/v1/messages` automatically.
- `anthropic/claude-sonnet-4.6` requires a **pay-as-you-go** key with a topped-up wallet (not included in the free plan).
- Verify exact model IDs on the [models page](https://iranrouter.com/en/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=claude-code-models-en).
- Full official guide: [iranrouter.com/en/docs/guides/tools/claude-code](https://iranrouter.com/en/docs/guides/tools/claude-code?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=claude-code-guide-en)
- Troubleshooting: [`../docs/troubleshooting.md`](../docs/troubleshooting.md)

---

<div dir="rtl">

## اتصال Claude Code به ایران‌روتر (فارسی)

[ایران‌روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=claude-code-intro-fa) درگاه رسمی API هوش مصنوعی در ایران است که با **یک کلید `ir-`** و پرداخت ریالی (بدون کارت ارزی) امکان اتصال به مدل‌های Claude، GPT، Gemini، DeepSeek و بیش از ۵۷۰ مدل دیگر را فراهم می‌کند.

### تنظیم در macOS / Linux

```bash
cp claude-code/env.sh.example claude-code/env.sh
chmod 600 claude-code/env.sh
source claude-code/env.sh
claude
```

### تنظیم در Windows (PowerShell)

```powershell
$env:ANTHROPIC_BASE_URL = "https://iranrouter.com/anthropic"
$env:ANTHROPIC_API_KEY = "ir-..."
$env:ANTHROPIC_MODEL = "anthropic/claude-sonnet-4.6"
claude
```

### نکات مهم

- مقدار `ANTHROPIC_BASE_URL` باید دقیقاً **`https://iranrouter.com/anthropic`** باشد (**بدون `/v1`**)، چون Claude Code خودش `/v1/messages` را اضافه می‌کند.
- مدل `anthropic/claude-sonnet-4.6` در پلن رایگان نیست؛ از کلید اعتباری (پرداخت به‌ازای مصرف) با کیف پول شارژشده استفاده کنید.
- کلید واقعی را داخل فایل JSON ذخیره نکنید و همیشه در متغیر محیطی بگذارید.
- [راهنمای رسمی فارسی Claude Code](https://iranrouter.com/fa/docs/guides/tools/claude-code?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=claude-code-guide-fa) · [فهرست مدل‌ها](https://iranrouter.com/fa/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=claude-code-models-fa) · [عیب‌یابی](../docs/troubleshooting.md)

> تنها وب‌سایت رسمی برند ایران‌روتر **iranrouter.com** است.

</div>
