# Arabic RTL Invoice Layout

Odoo 17 module. Technical name: `account_invoice_rtl_ar`.

## What it does

Replaces the body of the standard invoice PDF (**Print > Invoices**) with a right-to-left Arabic layout that uses the
Cairo font. The existing print action is kept, so nothing changes in how users print or send invoices. The company
header and footer of your document layout (Settings > General Settings > Document Layout) still wrap the page.

## Features

- Header band: an invoice box (فاتورة, invoice reference, issue date) and a company block with the company's own logo,
  name, city and street, phone, mobile, e-mail and website, all read from the company record.
- Customer box on one row: customer name, phone and area (city, or state when the city is empty).
- Items table: line number, product internal reference, product name, quantity, unit price and line total.
- The unit price is shown **after** the line discount (line subtotal / quantity). When a line has a discount, the
  list price is shown struck through under it with the discount percentage.
- Totals: the standard Odoo tax totals block.
- Footer: an optional note (for example a return policy) from a system parameter, and a contact line built from the
  company phone, mobile and e-mail.
- Cairo Regular and Bold fonts are shipped with the module.

## Screenshots

![Invoice printed with the Arabic right-to-left layout](account_invoice_rtl_ar/static/description/screenshot_1.png)
*Invoice printed with the Arabic right-to-left layout*

![Invoice with a discounted line: price after discount, list price struck through](account_invoice_rtl_ar/static/description/screenshot_2.png)
*Invoice with a discounted line: price after discount, list price struck through*

## Installation

1. Copy the `account_invoice_rtl_ar` folder into your addons path.
2. Update the Apps list and install **Arabic RTL Invoice Layout**.

## Configuration

- Company data: fill the logo, address, phone, mobile, e-mail and website of the company
  (Settings > Companies). Empty fields are left out of the invoice.
- Footer note (optional): activate the developer mode, go to **Settings > Technical > System Parameters** and create
  the key `account_invoice_rtl_ar.footer_note` with the text to print, for example `ملاحظة: لا يوجد استرجاع للمنتجات`.
  Without this parameter no note is printed.

## Usage

Open a customer invoice and use **Print > Invoices**, or send it by e-mail: the attached PDF uses the new layout.

## Dependencies

- `account` (Odoo 17 Community)

## Known limitations

- The layout applies to every invoice of every company in the database, in every language, because it inherits the
  standard `account.report_invoice_document` template. Uninstall the module to get the standard layout back.
- The labels of the layout are written in Arabic (there is no `ar.po`: Arabic is the source). To translate them into
  another language, start from `i18n/account_invoice_rtl_ar.pot`.
- The "invoice reference" box shows the source document (for example the sale order number) when there is one, else
  the invoice number.
- Section and note lines are not printed; only product lines are listed.

## Credits

- Cairo font: Copyright The Cairo Project Authors, SIL Open Font License 1.1 (<https://github.com/Gue3bara/Cairo>).

## License

LGPL-3 for the module code. The Cairo font files keep their own license (SIL OFL 1.1).

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Author

Mohamed Ali Abohsan

---

<div dir="rtl">

# قالب فاتورة عربي من اليمين إلى اليسار

وحدة لأودو 17. الاسم التقني: `account_invoice_rtl_ar`.

## ماذا تفعل

تستبدل محتوى ملف الفاتورة القياسي (**طباعة > الفواتير**) بتصميم عربي من اليمين إلى اليسار بخط Cairo.
يبقى زر الطباعة نفسه، فلا يتغير شيء في طريقة طباعة الفواتير أو إرسالها. رأس وتذييل تخطيط مستندات الشركة يبقيان حول الصفحة.

## المزايا

- شريط الرأس: مربع الفاتورة (المرجع وتاريخ الإصدار)، وبيانات الشركة: شعارها واسمها ومدينتها وشارعها وهاتفها وجوالها وبريدها وموقعها، كلها من سجل الشركة.
- مربع العميل في سطر واحد: الاسم والهاتف والمنطقة (المدينة، أو الولاية إذا كانت المدينة فارغة).
- جدول الأصناف: الرقم، كود الصنف، اسم المنتج، الكمية، سعر القطعة، الإجمالي.
- سعر القطعة يظهر **بعد** خصم السطر (إجمالي السطر ÷ الكمية). إذا كان على السطر خصم يظهر السعر الأصلي مشطوبًا تحته مع نسبة الخصم.
- الإجماليات: جدول الضرائب والإجماليات القياسي في أودو.
- التذييل: ملاحظة اختيارية (مثل سياسة الاسترجاع) من معامل نظام، وسطر تواصل من هاتف الشركة وجوالها وبريدها.
- خط Cairo العادي والعريض مرفقان مع الوحدة.

## لقطات الشاشة

![فاتورة مطبوعة بالتصميم العربي من اليمين إلى اليسار](account_invoice_rtl_ar/static/description/screenshot_1.png)
*فاتورة مطبوعة بالتصميم العربي من اليمين إلى اليسار*

![فاتورة فيها سطر عليه خصم: السعر بعد الخصم والسعر الأصلي مشطوب](account_invoice_rtl_ar/static/description/screenshot_2.png)
*فاتورة فيها سطر عليه خصم: السعر بعد الخصم والسعر الأصلي مشطوب*

## التثبيت

1. انسخ المجلد `account_invoice_rtl_ar` إلى مسار الإضافات.
2. حدّث قائمة التطبيقات وثبّت **Arabic RTL Invoice Layout**.

## الإعداد

- بيانات الشركة: أدخل الشعار والعنوان والهاتف والجوال والبريد والموقع (الإعدادات > الشركات). الحقول الفارغة لا تظهر في الفاتورة.
- ملاحظة التذييل (اختيارية): فعّل وضع المطوّر، ثم من **الإعدادات > تقني > معاملات النظام** أنشئ المفتاح
  `account_invoice_rtl_ar.footer_note` وضع فيه النص المطلوب. بدون هذا المعامل لا تُطبع أي ملاحظة.

## الاستخدام

افتح فاتورة عميل واختر **طباعة > الفواتير**، أو أرسلها بالبريد: الملف المرفق يستخدم التصميم الجديد.

## الاعتماديات

- `account` (أودو 17 المجتمعي)

## قيود معروفة

- التصميم يطبَّق على كل فواتير كل الشركات في قاعدة البيانات وبكل اللغات، لأنه يرث القالب القياسي `account.report_invoice_document`. أزل الوحدة لاستعادة التصميم القياسي.
- عناوين التصميم مكتوبة بالعربية مباشرة (لا يوجد ملف `ar.po` لأن العربية هي لغة المصدر). لترجمتها إلى لغة أخرى استعمل `i18n/account_invoice_rtl_ar.pot`.
- مربع "كود الفاتورة" يعرض المستند المصدر (مثل رقم طلب البيع) إن وُجد، وإلا رقم الفاتورة.
- سطور الأقسام والملاحظات لا تُطبع، فقط سطور المنتجات.

## الرخصة

LGPL-3 لكود الوحدة. ملفات خط Cairo لها رخصتها الخاصة (SIL OFL 1.1).

## المساهمة

نرحب بالبلاغات وطلبات الدمج. راجع [CONTRIBUTING.md](CONTRIBUTING.md).

## المؤلف

Mohamed Ali Abohsan

</div>

---

<sub>Icon based on [Lucide](https://lucide.dev) (ISC licence). Odoo is a trademark of Odoo S.A.; this module is not affiliated with Odoo S.A.</sub>
