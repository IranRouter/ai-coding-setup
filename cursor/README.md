# Cursor with IranRouter

[IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cursor-intro-en) is the official Iranian AI API gateway (`iranrouter.com`) giving developers access to GPT, Claude, Gemini, DeepSeek, and 570+ models with one `ir-` key and Rial billing — no foreign credit card needed.

## Step-by-step setup

1. Sign in at [iranrouter.com](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cursor-signin-en) and create a dedicated key in **Keys** (recommended: set a daily budget limit for IDE usage).
2. Open **Cursor Settings → Models**.
3. Enable **Override OpenAI Base URL** and enter:
   ```text
   https://iranrouter.com/v1
   ```
4. Paste your `ir-...` key into **OpenAI API Key** and enable it.
5. Click **Add Model** and enter an exact model ID from the [IranRouter models page](https://iranrouter.com/en/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cursor-models-en):
   - Free plan: `deepseek/deepseek-v4-flash:free`
   - Pay-as-you-go key: `deepseek/deepseek-v4-flash` (drop `:free`) or any other active model ID
6. Send a test prompt and check **Usage** in your IranRouter dashboard to confirm the request routed through IranRouter.

> See [`../docs/models-and-plans.md`](../docs/models-and-plans.md) and [`../docs/troubleshooting.md`](../docs/troubleshooting.md) if you hit `403` errors.

---

<div dir="rtl">

## اتصال Cursor به ایران روتر (فارسی)

[ایران روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cursor-intro-fa) درگاه رسمی API هوش مصنوعی در ایران است؛ با یک کلید `ir-` و پرداخت ریالی می‌توانید **Cursor** را بدون نیاز به کارت ارزی به صدها مدل برتر وصل کنید.

1. وارد [iranrouter.com](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cursor-signin-fa) شوید و یک کلید اختصاصی با سقف بودجهٔ روزانه بسازید.
2. در **Cursor Settings → Models** گزینهٔ **Override OpenAI Base URL** را فعال کنید و مقدار `https://iranrouter.com/v1` را وارد کنید.
3. کلید `ir-...` خود را در **OpenAI API Key** بگذارید و فعال کنید.
4. با **Add Model** شناسهٔ دقیق مدل را از [صفحهٔ مدل‌ها](https://iranrouter.com/fa/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cursor-models-fa) اضافه کنید (پلن رایگان: `:free`؛ کلید اعتباری: بدون `:free`).
5. بعد از اولین پرامپت، بخش **Usage** داشبورد ایران روتر را چک کنید تا از عبور درخواست مطمئن شوید.

- [شروع سریع فارسی](https://iranrouter.com/fa/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-ai-coding-setup&utm_content=cursor-quickstart-fa) · [عیب‌یابی](../docs/troubleshooting.md)

> تنها وب‌سایت رسمی برند ایران روتر **iranrouter.com** است.

</div>
