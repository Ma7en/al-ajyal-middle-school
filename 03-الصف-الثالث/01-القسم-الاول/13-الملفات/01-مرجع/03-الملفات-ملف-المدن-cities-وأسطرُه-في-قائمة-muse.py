# الدرس: الملفات (ثالث متوسط - القسم الأول)
# المطلوب: برنامج cities.txt مجمّعًا: إنشاء الملف بالكود بوضع w وكتابة أربع مدن، قراءته، تخزين أسطره في قائمة وتنظيفها من \n بـ replace، وقراءتها بـ readlines
# صفحة الكتاب: 206-208 | النوع: مثال
# تصحيح الكتاب: يقول إنه سيكتب خمسة أسماء لمدن لكنه يكتب أربعًا فقط، وكل النواتج مبنية على أربع

# إنشاء cities.txt وكتابة أربع مدن كل مدينة بسطر (علامة \n تفصل الأسطر)
f = open('cities.txt', 'w')
f.write('Riyadh\n')
f.write('Jeddah\n')
f.write('Abha\n')
f.write('Dammam\n')
f.close()

# قراءة الملف وعرضه
f = open('cities.txt', 'r')
print(f.read())
f.close()

# تخزين كل سطر في قائمة: كل عنصر يحمل علامة السطر الجديد \n معه
citiesList = []
f = open('cities.txt', 'r')
for i in range(4):
    city = f.readline()
    citiesList.append(city)
f.close()
print(citiesList)

# تنظيف الأسطر من \n بدالة replace للحصول على أسماء نظيفة
citiesList = []
f = open('cities.txt', 'r')
for i in range(4):
    city = f.readline()
    c = city.replace('\n', '')
    citiesList.append(c)
f.close()
print(citiesList)

# دالة readlines تقرأ جميع الأسطر وترجعها قائمة دون حلقة قراءة
f = open('cities.txt', 'r')
print(f.readlines())
f.close()
