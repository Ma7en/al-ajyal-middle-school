# الدرس: 13 جداول بيانات إكسل في بايثون (الصف الثاني المتوسط - القسم الأول)
# المطلوب: قراءة ملف التغذية nutrition.xlsx بـ openpyxl: أسماء الأوراق والأبعاد وقيمة C3 وحقائق الحليب وعمود السعرات
# صفحة الكتاب: 174–178
# النوع: مثال
# ملف nutrition.xlsx الأصلي غير متوفر؛ الملف المرافق بنفس الرقم 02 معاد بناؤه من جدول
# لقطة الكتاب ص176 (ورقتا arabic وenglish، 12 صفًا و11 عمودًا). تصحيحات: max_column
# تساوي 11 لا 12 كما في ناتج الكتاب، وكود iter_rows بـ min_col=3 يطبع 9 قيم تبدأ بـ 61
# لا 10 قيم تبدأ بـ 88.1 كما في ناتج الكتاب (ذاك من min_col=2)، وكربوهيدرات الحليب 4.63 لا 5.63.


import openpyxl

import glob
import os

# العثور على ملف التغذية: nutrition.xlsx أو الملف المرافق المعاد بناؤه بجانب هذا المقطع
here = os.path.dirname(os.path.abspath(__file__))
candidates = [os.path.join(here, "nutrition.xlsx"), "nutrition.xlsx"]
candidates += sorted(glob.glob(os.path.join(here, "*nutrition*muse.xlsx")))
path = next((p for p in candidates if os.path.exists(p)), "nutrition.xlsx")

wb = openpyxl.load_workbook(path)          # تحميل دفتر العمل
sheet_name = wb.sheetnames                 # أسماء أوراق العمل في الدفتر
print("يحتوي ملف إكسل على أوراق العمل التالية:", sheet_name)

sheet_obj = wb["arabic"]                   # أخذ ورقة arabic من الدفتر
row = sheet_obj.max_row                    # الصف الأقصى: عدد الصفوف
column = sheet_obj.max_column              # العمود الأقصى: عدد الأعمدة
print("عدد الصفوف:", row)
print("عدد الأعمدة:", column)

# الوصول إلى قيمة خلية: سعرات الحليب في C3
position = "C3"
cell = sheet_obj[position]
value = cell.value                         # سمة value تعيد قيمة الخلية لا كائنها
print(value)

# حقائق الحليب كلها بـ iter_rows: الصف 3 من العمود 3 إلى 11
rows = sheet_obj.iter_rows(min_row=3, max_row=3, min_col=3, max_col=11)
print("حقائق غذائية عن الحليب:", end=" ")
for row in rows:
    for cell in row:
        print(cell.value, end=" ")
print()

# عمود السعرات بـ iter_cols: العمود 3 من الصف 3 إلى 12
cols = sheet_obj.iter_cols(min_col=3, max_col=3, min_row=3, max_row=12)
print("سعرات المكونات:", end=" ")
for col in cols:
    for cell in col:
        print(cell.value, end=" ")
print()
