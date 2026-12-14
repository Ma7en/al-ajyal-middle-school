# الدرس: الملفات (ثالث متوسط - القسم الأول)
# المطلوب: برنامج عدّ كلمة في ملف Riyadh.txt: إدخال كلمة وعدّ مرات ظهورها في الأسطر بـ readlines وcount
# صفحة الكتاب: 208-209 | النوع: مثال
# الكتاب يطلب تجهيز Riyadh.txt بنص من عشرة أسطر عن الرياض أولًا؛
# النص أدناه نموذجي موثّق (ليس حرفيًا من الكتاب) وكلمة Riyadh تظهر فيه مرتين كما في ناتج الكتاب،
# ويجهّزه الكود عند غياب الملف حتى يعمل البرنامج فورًا. جرّب إدخال: Riyadh

import os

if not os.path.exists('Riyadh.txt'):
    f = open('Riyadh.txt', 'w')
    f.write('Riyadh is the capital of Saudi Arabia.\n')
    f.write('It is located in the center of the country.\n')
    f.write('The city has many tall and modern buildings.\n')
    f.write('Its airport connects it with cities around the world.\n')
    f.write('Many people visit Riyadh every year.\n')
    f.write('The weather is hot in summer and mild in winter.\n')
    f.write('There are large parks and shopping malls in the city.\n')
    f.write('The National Museum tells the history of the kingdom.\n')
    f.write('Students study in many schools and universities there.\n')
    f.write('It keeps growing and developing every day.\n')
    f.close()

f = open('Riyadh.txt', 'r')
counter = 0
word = input('Type a word: ')
datafile = f.readlines()        # جميع أسطر الملف في قائمة
for line in datafile:
    nb = line.count(word)       # مرات ظهور الكلمة في هذا السطر
    counter = counter + nb
f.close()
print('Word count for', word, 'in file:', counter)
