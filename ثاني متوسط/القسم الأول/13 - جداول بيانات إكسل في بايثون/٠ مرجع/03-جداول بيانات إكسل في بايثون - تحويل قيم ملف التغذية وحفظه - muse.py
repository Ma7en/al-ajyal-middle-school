# الدرس: 13 جداول بيانات إكسل في بايثون (الصف الثاني المتوسط - القسم الأول)
# المطلوب: كتابة القيم في ملف التغذية وتحويلها من لكل 100 جرام إلى لكل 30 جرامًا وحفظ الملف
# صفحة الكتاب: 179–180
# النوع: مثال
# الكتاب يحفظ فوق nutrition.xlsx نفسه؛ هنا يُنسخ الأصل أولًا إلى nutrition-30g.xlsx
# ويُحوَّل ويُحفظ النسخ فقط حتى لا يتلف الأصل، لأن تشغيل التحويل مرتين يحوّل مرتين.
# تحقق عددي: سعرات الحليب 61 تصبح 18.3، وماؤه 88.1 يصبح 26.43.


import openpyxl
import shutil

import glob
import os

# العثور على ملف التغذية: nutrition.xlsx أو الملف المرافق المعاد بناؤه بجانب هذا المقطع
here = os.path.dirname(os.path.abspath(__file__))
candidates = [os.path.join(here, "nutrition.xlsx"), "nutrition.xlsx"]
candidates += sorted(glob.glob(os.path.join(here, "*nutrition*muse.xlsx")))
path = next((p for p in candidates if os.path.exists(p)), "nutrition.xlsx")

# نسخ الأصل قبل الحفظ حتى يبقى ملف القيم لكل 100 جرام سليمًا
copy_path = os.path.join(os.path.dirname(os.path.abspath(path)), "nutrition-30g.xlsx")
shutil.copyfile(path, copy_path)

wb = openpyxl.load_workbook(copy_path)
sheet_obj = wb["arabic"]

# تغيير عنوان الكمية في B1 من «100 جرام» إلى «30 جرام»
sheet_obj.cell(row=1, column=2).value = "30 جرام"

# تحويل كل قيمة تغذية: الصفوف 3-12 والأعمدة 2-11 (دون عمود الأسماء النصي)
for row in range(3, 13):
    for col in range(2, 12):
        old_value = sheet_obj.cell(row=row, column=col).value
        new_value = float(old_value) * 30 / 100
        sheet_obj.cell(row=row, column=col).value = new_value

wb.save(copy_path)     # لا يثبت التغيير في الملف إلا بالحفظ
print("تم تحويل القيم إلى لكل 30 جرامًا وحفظها في:", copy_path)
