# Troubleshooting AI Coding Tools with IranRouter

Common errors and fast fixes when connecting coding tools to [IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=trouble-intro-en).

| Symptom / Error | Cause | Fix |
|---|---|---|
| `404 Not Found` on OpenAI tools | Base URL is missing `/v1` or has `/chat/completions` appended | Use exactly `https://iranrouter.com/v1` |
| `404 Not Found` on Claude Code | `ANTHROPIC_BASE_URL` includes `/v1` | Use exactly `https://iranrouter.com/anthropic` (no `/v1`) |
| `401 Unauthorized` | Invalid, missing, or revoked API key | Check `IRANROUTER_API_KEY` / `ANTHROPIC_API_KEY` starts with `ir-` |
| `403 model_plan_only` | Used a `:free` model ID with a pay-as-you-go key | Remove `:free` from the model ID |
| `403 model_not_in_free_tier` | Used a paid model with a free-plan key | Switch to a free model or use a topped-up pay-as-you-go key |
| Requests missing in **Usage** | Tool ignored the custom base URL | Run `python3 scripts/check_setup.py --config <file>` and re-check the exact setting name |
| `429 Too Many Requests` | Rate limit or daily budget cap reached | Wait briefly or review limits in the IranRouter dashboard |

Official error reference: [iranrouter.com/en/docs/errors](https://iranrouter.com/en/docs/errors?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=trouble-errors-en).

---

<div dir="rtl">

## عیب‌یابی اتصال ابزارهای کدنویسی به ایران‌روتر (فارسی)

- **خطای `404` در Cursor / opencode / Cline / Continue:** آدرس پایه باید دقیقاً `https://iranrouter.com/v1` باشد (بدون `/chat/completions` یا `/responses`).
- **خطای `404` در Claude Code:** مقدار `ANTHROPIC_BASE_URL` باید دقیقاً `https://iranrouter.com/anthropic` باشد (**بدون `/v1`**).
- **خطای `401`:** کلید `ir-` معتبر نیست یا در متغیر محیطی بارگذاری نشده است.
- **خطای `403 model_plan_only`:** با کلید اعتباری نباید از پسوند `:free` استفاده کنید.
- **خطای `403 model_not_in_free_tier`:** مدل انتخابی در پلن رایگان نیست؛ مدل رایگان انتخاب کنید یا کلید را روی پرداخت به‌ازای مصرف بگذارید.
- **درخواست در بخش Usage داشبورد دیده نمی‌شود:** یعنی Base URL ابزار هنوز روی ایران‌روتر تنظیم نشده است.

برای بررسی آفلاین فایل تنظیمات خود اجرا کنید:

```bash
python3 scripts/check_setup.py --config <path-to-config>
```

- [مستندات رسمی خطاهای ایران‌روتر](https://iranrouter.com/en/docs/errors?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=trouble-errors-fa) · [شروع سریع فارسی](https://iranrouter.com/fa/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=trouble-quickstart-fa)

> تنها وب‌سایت رسمی برند ایران‌روتر **iranrouter.com** است.

</div>
