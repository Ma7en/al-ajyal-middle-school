# الدرس: الملفات (ثالث متوسط - القسم الأول)
# المطلوب: برنامج file.txt مجمّعًا: قراءته بـ read وreadline وحلقة while، إلحاق نص جديد بوضع a، ثم الكتابة بوضع w واستبدال المحتوى
# صفحة الكتاب: 203-206 | النوع: مثال
# الكتاب يطلب إنشاء file.txt يدويًا بالمفكرة بثلاثة أسطر في مجلد البرنامج؛
# هنا يجهّز الكود الملف نفسه عند غيابه حتى يعمل البرنامج فورًا، وبقية المنطق كما في الكتاب.
# لإعادة التجربة من البداية احذف file.txt ثم شغّل من جديد.

import os

if not os.path.exists('file.txt'):
    f = open('file.txt', 'w')
    f.write('Welcome to Python!\n')
    f.write('Programming is great!\n')
    f.write("Let's start programming . . .")
    f.close()

# قراءة الملف كاملًا بـ read()
f = open('file.txt', 'r')
print(f.read())
f.close()

# قراءة سطر واحد في كل مرة بـ readline() والمؤشر يتقدم للسطر التالي
f = open('file.txt', 'r')
print(f.readline())
print(f.readline())
f.close()

# قراءة جميع الأسطر بحلقة while (تتوقف عند سلسلة فارغة في نهاية الملف)
# ملحوظة: print(line) يضيف سطرًا جديدًا فوق علامة السطر في line فقد تظهر أسطر فارغة بين الأسطر
f = open('file.txt', 'r')
line = f.readline()
while line:
    print(line)
    line = f.readline()
f.close()

# إلحاق نص جديد بنهاية الملف بوضع a (المحتوى القديم يبقى)
f = open('file.txt', 'a')
f.write('\nThis is the new text. ')
f.close()

f = open('file.txt', 'r')
print(f.read())
f.close()

# الكتابة بوضع w: تستبدل محتوى الملف كله (تحذير: w يمحو القديم لحظة الفتح)
f = open('file.txt', 'w')
f.write('The previous text has been deleted . . . ')
f.close()

f = open('file.txt', 'r')
print(f.read())
f.close()
