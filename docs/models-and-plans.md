# Models & Plans Guide

[IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=models-doc-intro-en) uses exact model IDs from its catalogue at [iranrouter.com/en/models](https://iranrouter.com/en/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=models-doc-list-en).

## Free plan vs Pay-as-you-go

| Account / Key type | Example Model ID | Notes |
|---|---|---|
| **Free plan** | `deepseek/deepseek-v4-flash:free` | Included for new accounts. Calling a model outside the free tier returns `403 model_not_in_free_tier`. |
| **Pay-as-you-go** | `deepseek/deepseek-v4-flash` (no `:free`) | Calling a `:free` ID on a pay-as-you-go key returns `403 model_plan_only`. |
| **Claude Code (Anthropic)** | `anthropic/claude-sonnet-4.6` | Requires a pay-as-you-go key with a topped-up wallet. |

## Recommended key hygiene for coding tools

- Create a **separate API key** for each IDE/agent (e.g. one for Cursor, one for Claude Code).
- Set a **daily budget cap** on every key so an agent loop cannot drain your wallet unexpectedly.
- List the exact models your key can call with **zero token cost**:
  ```bash
  export IRANROUTER_API_KEY="ir-..."
  python3 scripts/check_setup.py --live
  ```

---

<div dir="rtl">

## راهنمای مدل‌ها و پلن‌ها (فارسی)

در [ایران‌روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=models-doc-intro-fa) شناسهٔ دقیق مدل‌ها در [فهرست مدل‌ها](https://iranrouter.com/fa/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=models-doc-list-fa) قرار دارد.

- **پلن رایگان:** از شناسهٔ دارای پسوند `:free` مثل `deepseek/deepseek-v4-flash:free` استفاده کنید. اگر مدلی خارج از پلن رایگان صدا زده شود، خطای `403 model_not_in_free_tier` می‌گیرید.
- **کلید اعتباری (پرداخت به‌ازای مصرف):** پسوند `:free` را بردارید (مثلاً `deepseek/deepseek-v4-flash`). ارسال شناسهٔ `:free` با کلید اعتباری خطای `403 model_plan_only` برمی‌گرداند.
- **Claude Code:** مدل `anthropic/claude-sonnet-4.6` نیازمند کلید اعتباری با کیف پول شارژشده است.
- **امنیت و کنترل هزینه:** برای هر ابزار کدنویسی یک کلید جداگانه با سقف مصرف روزانه بسازید.

> تنها وب‌سایت رسمی برند ایران‌روتر **iranrouter.com** است.

</div>
