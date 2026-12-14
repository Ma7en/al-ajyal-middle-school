# الدرس: المكتبات البرمجية (ثالث متوسط - القسم الأول)
# المطلوب: مثال يوم التأسيس: حساب عدد الأيام المتبقية حتى 22 فبراير بـ datetime.date ومعالجة مضيّه هذا العام
# صفحة الكتاب: 162 | النوع: مثال
# تصحيح على الكتاب: الناتج المطبوع في الكتاب 79 لا يطابق حسابه هو؛
# فمن 15 نوفمبر 2023 إلى 22 فبراير 2024 تسعة وتسعون يومًا (99).

from datetime import date

today = date.today()                        # تاريخ اليوم
foundationDay = date(today.year, 2, 22)     # يوم التأسيس: 22 فبراير من السنة الحالية

# إن كان يوم التأسيس قد مضى هذا العام، نحسب ليوم التأسيس في السنة التالية
if foundationDay < today:
    foundationDay = foundationDay.replace(year=today.year + 1)

print(foundationDay - today)                # الفرق بين التاريخين
print((foundationDay - today).days)         # عدد الأيام المتبقية
