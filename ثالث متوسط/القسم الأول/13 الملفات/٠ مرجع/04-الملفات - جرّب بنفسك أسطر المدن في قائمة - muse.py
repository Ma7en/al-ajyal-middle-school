# الدرس: الملفات (ثالث متوسط - القسم الأول)
# المطلوب: جرّب بنفسك: تخزين أسطر cities.txt في قائمة بحلقة range(5) وملاحظة العنصر الخامس الفارغ
# صفحة الكتاب: 207-208 | النوع: تدريب (جرّب بنفسك)
# ملحوظة: الكتاب كتب أربع مدن فقط، فالقراءة الخامسة بعد نهاية الملف ترجع سلسلة فارغة
# ويصبح العنصر الخامس في القائمة '' — لاحظ ذلك في الناتج، والحلقة الصحيحة لأربع مدن هي range(4)

import os

# تجهيز cities.txt عند غيابه بنفس مدن الكتاب الأربع حتى يعمل البرنامج فورًا
if not os.path.exists('cities.txt'):
    f = open('cities.txt', 'w')
    f.write('Riyadh\n')
    f.write('Jeddah\n')
    f.write('Abha\n')
    f.write('Dammam\n')
    f.close()

citiesList = []
f = open('cities.txt', 'r')
for i in range(5):
    city = f.readline()
    c = city.replace('\n', '')
    citiesList.append(c)
f.close()
print(citiesList)   # ['Riyadh', 'Jeddah', 'Abha', 'Dammam', '']
