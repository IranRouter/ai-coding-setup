# Continue (VS Code / JetBrains) with IranRouter

[IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=continue-intro-en) is the official Iranian AI API gateway (`iranrouter.com`) with one `ir-` key, Rial billing, and OpenAI-compatible endpoints.

## Setup

1. Copy [`config.yaml.example`](config.yaml.example) to `~/.continue/config.yaml` (Windows: `%USERPROFILE%\.continue\config.yaml`).
2. Set `IRANROUTER_API_KEY` in Continue's secrets manager (or environment) — never paste a real key into `config.yaml`.
3. Validate offline:
   ```bash
   python3 scripts/check_setup.py --config ~/.continue/config.yaml
   ```

## Notes

- Uses Continue's `schema: v1` YAML format with `provider: openai`.
- `apiBase` must stop at `https://iranrouter.com/v1` (without `/chat/completions`).
- On a **pay-as-you-go** key, drop `:free` (`deepseek/deepseek-v4-flash`) or select any active ID from the [models page](https://iranrouter.com/en/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=continue-models-en).

---

<div dir="rtl">

## اتصال Continue به ایران روتر (فارسی)

با [ایران روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=continue-intro-fa) (درگاه رسمی API هوش مصنوعی در ایران با پرداخت ریالی) می‌توانید اکستنشن **Continue** را در VS Code و JetBrains بدون نیاز به کارت ارزی راه‌اندازی کنید.

1. فایل [`config.yaml.example`](config.yaml.example) را به `~/.continue/config.yaml` کپی کنید.
2. مقدار `IRANROUTER_API_KEY` را در بخش secrets اکستنشن Continue قرار دهید.
3. مقدار `apiBase` دقیقاً `https://iranrouter.com/v1` است (بدون `/chat/completions`).

- [شروع سریع فارسی](https://iranrouter.com/fa/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=continue-quickstart-fa) · [فهرست مدل‌ها](https://iranrouter.com/fa/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=continue-models-fa)

> تنها وب‌سایت رسمی برند ایران روتر **iranrouter.com** است.

</div>
