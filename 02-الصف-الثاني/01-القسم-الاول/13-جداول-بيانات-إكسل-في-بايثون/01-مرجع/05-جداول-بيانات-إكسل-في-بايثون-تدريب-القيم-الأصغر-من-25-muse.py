# الدرس: 13 جداول بيانات إكسل في بايثون (الصف الثاني المتوسط - القسم الأول)
# المطلوب: تدريب 4: طباعة قيم ملف التغذية الأصغر من 25 بحلقتين متداخلتين
# صفحة الكتاب: 181–182
# النوع: تدريب
# على جدول الكتاب توجد 47 قيمة أصغر من 25؛ تُطبع مع اسم المكون ورقم العمود لتعرف مصدرها.


import openpyxl

import glob
import os

# العثور على ملف التغذية: nutrition.xlsx أو الملف المرافق المعاد بناؤه بجانب هذا المقطع
here = os.path.dirname(os.path.abspath(__file__))
candidates = [os.path.join(here, "nutrition.xlsx"), "nutrition.xlsx"]
candidates += sorted(glob.glob(os.path.join(here, "*nutrition*muse.xlsx")))
path = next((p for p in candidates if os.path.exists(p)), "nutrition.xlsx")

wb = openpyxl.load_workbook(path)
sheet_obj = wb["arabic"]

count = 0
for row in range(3, 13):               # صفوف المكونات العشرة
    name = sheet_obj.cell(row=row, column=1).value
    for col in range(2, 12):           # أعمدة القيم من الماء إلى البوتاسيوم
        value = sheet_obj.cell(row=row, column=col).value
        if isinstance(value, (int, float)) and value < 25:
            print(name, "- العمود", col, ":", value)
            count = count + 1
print("عدد القيم الأصغر من 25:", count)
