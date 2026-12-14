# الدرس: المكتبات البرمجية (ثالث متوسط - القسم الأول)
# المطلوب: نموذجا time وdatetime: عرض الوقت الحالي منسّقًا بـ strftime وتاريخ اليوم وأجزاؤه (اليوم والشهر والسنة)
# صفحة الكتاب: 161–162 | النوع: مثال
# النواتج تختلف بحسب لحظة التشغيل وجهازك، وهذا مقصود.

import time
import datetime

# الوقت بتنسيق 24 ساعة، ثم اسم اليوم وصباحًا أم مساءً
print(time.strftime("%H:%M"), time.strftime("%A %p"))

# تاريخ اليوم بصيغة سنة-شهر-يوم
print(datetime.date.today())

# أجزاء تاريخ اليوم بسماته: اليوم والشهر والسنة
print(datetime.date.today().day)
print(datetime.date.today().month)
print(datetime.date.today().year)
