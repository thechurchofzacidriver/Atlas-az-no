# اطلس از نو · Atlas az-no

**یک موتور پرامپت ماژولار که عکس یک آدم واقعی را به کاراکتر کلکسیونیِ سه‌بعدی تبدیل می‌کند** (خمیر، نمد، فوم، پاستیل شکری یا هر متریال دلخواه)، با کتابخانهٔ ۵۰۰ پرامپت، قفل هویت، لباس، صحنه، پک کاراکتر، کانتکت‌شیت و خروجی برای مدل‌های مختلف.

🌐 **نسخهٔ وب (اپ اطلس):** https://thechurchofzacidriver.github.io/Atlas-az-no/

> A modular prompt engine (Claude skill + static web app) that turns a real person's photo into a collectible 3D caricature character. 500-prompt library, identity locks, wardrobe, scene sets, character packs, contact sheets and per-model exports (Gemini, ChatGPT, Qwen, Grok, ComfyUI).

## چه چیزی در این ریپو است

| مسیر | محتوا |
|---|---|
| `skill/` | اسکیل Claude به نام `atlas-az-no` (`SKILL.md`، ماژول‌های `references/modules/00…12`، دادهٔ ۵۰۰ پرامپت در `data/`، اسکریپت `scripts/atlas.py`) |
| `docs/` | اپ وب ایستا (بدون سرور و بدون درخواست بیرونی؛ فونت‌ها محلی) که با GitHub Pages منتشر می‌شود |
| `atlas-az-no.skill` | همان اسکیل به‌صورت بستهٔ آمادهٔ نصب (فایل zip با پسوند `.skill`) |

## استفاده

### ۱. اپ وب
نشانی بالا را باز کنید: یک دسته را انتخاب کنید، کارت را بزنید، «کپی پرامپت» را بزنید و همراه عکستان در مدل تصویری بچسبانید. اپ بدون اینترنت هم پس از بارگذاری کار می‌کند و فایل‌ها نسبی‌اند؛ پوشهٔ `docs/` را روی هر هاست ایستایی می‌توان گذاشت.

### ۲. اسکیل Claude
فایل `atlas-az-no.skill` را از ریشهٔ ریپو بردارید و از بخش Skills در تنظیمات Claude بارگذاری کنید (اگر سازمانتان اجازه دهد). سپس با عبارت‌هایی مثل «اطلس از نو»، «تبدیل عکس به کاراکتر» یا «پرامپت کاراکتر» فعال می‌شود. اسکیل ابتدا پنج محور را می‌پرسد: ورودی، هدف، **دامنه** (پرامپت روی کدام بخش اثر کند)، **حالت سوژه** (حفظ یا تغییر ژست) و مدل مقصد.

### ۳. خط فرمان (بدون Claude)
```bash
cd skill
python scripts/atlas.py search "sleepy" --fam emotion
python scripts/atlas.py get 26.01
python scripts/atlas.py compose 26.01 --level L2 --locks glasses \
    --material sugarpastille --scope scene --pose keep
```
فقط Python 3 لازم است. خروجی هر بار پرامپت نهایی به‌همراه خط NEGATIVE است.

## اصول طراحی
- چشم‌ها در هر متریالی واقع‌گرایانه و زنده می‌مانند.
- هویت اول: قفل‌ها و جملهٔ «حفظ دقیق هویت» در هر ویرایشی می‌مانند.
- متریال فقط همان‌جا اعمال می‌شود که دامنه می‌گوید و این در خود متن پرامپت صریح نوشته می‌شود.
- اگر هدف خارج از کتابخانه باشد، کتابخانه گسترش می‌یابد، نه اینکه پرامپت اشتباه تحمیل شود.

## ساختار دادهٔ پرامپت‌ها
۵۰۰ پرامپت در ۸ خانواده و ۵۰ دسته: `shape`، `emotion`، `body`، `type`، `trouble`، `material`، `world`، `collect` (فایل‌های `skill/data/prompts/*.json`). فهرست دسته‌ها در `skill/data/categories.json` است.

## انتشار و به‌روزرسانی نسخهٔ وب
Pages از شاخهٔ `main` و پوشهٔ `/docs` ساخته می‌شود. با هر push به `main` نسخهٔ وب خودکار به‌روز می‌شود.

## مجوز
کد، دادهٔ پرامپت‌ها و اپ وب تحت [مجوز MIT](LICENSE) هستند. فونت‌های داخل `docs/fonts` تحت SIL OFL 1.1 هستند (مجوزها کنار فایل‌ها).

## دربارهٔ پروژه
بخشی از اکوسیستم «فاطمه از نو». دربارهٔ برند: https://www.instagram.com/azno.ba.fateme/
