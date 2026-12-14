# الدرس: 13 جداول بيانات إكسل في بايثون (الصف الثاني المتوسط - القسم الأول)
# المطلوب: تدريب 3: طباعة عناوين أعمدة ملف التغذية بـ iter_rows
# صفحة الكتاب: 181–182
# النوع: تدريب
# العناوين في الصف 2 من العمود 1 إلى 11.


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

rows = sheet_obj.iter_rows(min_row=2, max_row=2, min_col=1, max_col=11)
for row in rows:
    for cell in row:
        print(cell.value, end=" | ")
print()
