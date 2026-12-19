# opencode with IranRouter

[IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=opencode-intro-en) is the official Iranian AI API gateway (`iranrouter.com`) offering GPT, Claude, Gemini, DeepSeek, and 570+ models through one `ir-` API key with Rial billing.

## Setup (macOS / Linux)

```bash
mkdir -p ~/.config/opencode
cp opencode/opencode.json.example ~/.config/opencode/opencode.json
export IRANROUTER_API_KEY="ir-..."
opencode
```

## Setup (Windows PowerShell)

```powershell
New-Item -ItemType Directory -Force "$HOME\.config\opencode" | Out-Null
Copy-Item opencode/opencode.json.example "$HOME\.config\opencode\opencode.json"
$env:IRANROUTER_API_KEY = "ir-..."
opencode
```

## Verify offline

```bash
python3 scripts/check_setup.py --config ~/.config/opencode/opencode.json
```

## Notes

- No API key is stored in `opencode.json` — it reads `IRANROUTER_API_KEY` from your environment via `"env": ["IRANROUTER_API_KEY"]`.
- Free plan uses `deepseek/deepseek-v4-flash:free`. On a **pay-as-you-go** key, drop `:free` (`deepseek/deepseek-v4-flash`) or add other IDs from the [models page](https://iranrouter.com/en/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=opencode-models-en).
- See [`../docs/models-and-plans.md`](../docs/models-and-plans.md) and [`../docs/troubleshooting.md`](../docs/troubleshooting.md).

---

<div dir="rtl">

## اتصال opencode به ایران‌روتر (فارسی)

با [ایران‌روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=opencode-intro-fa) (درگاه رسمی API هوش مصنوعی در ایران با پرداخت ریالی و بدون کارت ارزی) می‌توانید **opencode** را مستقیماً به بیش از ۵۷۰ مدل هوش مصنوعی وصل کنید.

1. فایل [`opencode.json.example`](opencode.json.example) را در `~/.config/opencode/opencode.json` (یا ریشهٔ پروژه با نام `opencode.json`) کپی کنید.
2. کلید `ir-...` خود را در متغیر محیطی `IRANROUTER_API_KEY` بگذارید (هیچ کلیدی در JSON ذخیره نمی‌شود).
3. در پلن رایگان از `:free` استفاده کنید و در کلید اعتباری پسوند `:free` را بردارید.

- [شروع سریع فارسی](https://iranrouter.com/fa/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=opencode-quickstart-fa) · [فهرست مدل‌ها](https://iranrouter.com/fa/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=opencode-models-fa) · [راهنمای پلن‌ها](../docs/models-and-plans.md)

> تنها وب‌سایت رسمی برند ایران‌روتر **iranrouter.com** است.

</div>
