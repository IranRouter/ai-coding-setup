# Cline (VS Code) with IranRouter

[IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cline-intro-en) is the official Iranian AI API gateway (`iranrouter.com`) providing OpenAI-compatible access to 570+ models with one `ir-` key and Rial billing.

## Step-by-step setup

1. Open **Cline** settings in VS Code (gear icon).
2. Set **API Provider** to **OpenAI Compatible**.
3. Set **Base URL** to:
   ```text
   https://iranrouter.com/v1
   ```
   Do **not** append `/chat/completions`.
4. Set **API Key** to your `ir-...` key (create a dedicated key with a daily budget limit).
5. Set **Model ID** to an exact ID from the [models page](https://iranrouter.com/en/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cline-models-en) that supports **tool calling**:
   - Free plan: `deepseek/deepseek-v4-flash:free`
   - Pay-as-you-go key: `deepseek/deepseek-v4-flash` (drop `:free`) or another tool-capable coding model.

> See [`../docs/models-and-plans.md`](../docs/models-and-plans.md) and [`../docs/troubleshooting.md`](../docs/troubleshooting.md).

---

<div dir="rtl">

## اتصال Cline به ایران‌روتر (فارسی)

با [ایران‌روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cline-intro-fa) (درگاه رسمی API هوش مصنوعی در ایران با پرداخت ریالی) می‌توانید **Cline** را در VS Code بدون کارت ارزی اجرا کنید.

1. تنظیمات اکستنشن **Cline** را باز کنید.
2. گزینهٔ **API Provider** را روی **OpenAI Compatible** قرار دهید.
3. مقدار **Base URL** را دقیقاً `https://iranrouter.com/v1` بگذارید (بدون `/chat/completions`).
4. کلید `ir-...` و یک **Model ID** دارای قابلیت **Tool Calling** را از [فهرست مدل‌های ایران‌روتر](https://iranrouter.com/fa/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cline-models-fa) وارد کنید.

- [شروع سریع فارسی](https://iranrouter.com/fa/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cline-quickstart-fa) · [عیب‌یابی](../docs/troubleshooting.md)

> تنها وب‌سایت رسمی برند ایران‌روتر **iranrouter.com** است.

</div>
