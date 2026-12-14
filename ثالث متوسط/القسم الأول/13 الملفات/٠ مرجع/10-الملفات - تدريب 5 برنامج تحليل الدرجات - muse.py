# الدرس: الملفات (ثالث متوسط - القسم الأول)
# المطلوب: تدريب 5 (ب): برنامج تحليل الدرجات يعبّئ Names.txt وDegrees.txt وينتج Success.txt للناجحين وFails.txt للراسبين بأسمائهم ودرجاتهم (ناجح عند 50 فأكثر)
# صفحة الكتاب: 213-214 | النوع: تدريب
# ملحوظة: أسماء الطلبة ودرجاتهم نموذجية موثّقة (الكتاب يتركها لعدد N من طلبة الصف)،
# وفيها درجة 50 بالضبط لاختبار حالة الحد. يجهّز الكود ملفي الأسماء والدرجات عند غيابهما
# حتى يعمل فورًا، وملفا النتائج ينتجهما البرنامج بوضع w في كل تشغيل.

import os

# تعبئة ملف الأسماء عند غيابه
if not os.path.exists('Names.txt'):
    f = open('Names.txt', 'w')
    f.write('Ahmed\n')
    f.write('Sara\n')
    f.write('Khalid\n')
    f.write('Noura\n')
    f.write('Omar\n')
    f.close()

# تعبئة ملف الدرجات عند غيابه (بنفس ترتيب الأسماء)
if not os.path.exists('Degrees.txt'):
    f = open('Degrees.txt', 'w')
    f.write('85\n')
    f.write('50\n')
    f.write('42\n')
    f.write('95\n')
    f.write('30\n')
    f.close()

# قراءة الأسماء والدرجات قائمتين (كل سطر عنصر)
f = open('Names.txt', 'r')
names = f.readlines()
f.close()
f = open('Degrees.txt', 'r')
degrees = f.readlines()
f.close()

# فتح ملفي النتائج للكتابة وفرز الطلبة: ناجح إذا كانت الدرجة 50 فأكثر
success = open('Success.txt', 'w')
fails = open('Fails.txt', 'w')
for i in range(len(names)):
    name = names[i].replace('\n', '')
    degree = int(degrees[i])
    if degree >= 50:
        success.write(name + ': ' + str(degree) + '\n')
    else:
        fails.write(name + ': ' + str(degree) + '\n')
success.close()
fails.close()

# عرض محتوى ملفي النتائج
f = open('Success.txt', 'r')
print('Success:')
print(f.read())
f.close()
f = open('Fails.txt', 'r')
print('Fails:')
print(f.read())
f.close()
