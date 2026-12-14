# الدرس: الملفات (ثالث متوسط - القسم الأول)
# المطلوب: برنامج grades.txt: قراءة درجات خمس مواد وحساب المجموع والمتوسط وإلحاق النتيجتين بنهاية الملف بوضع a
# صفحة الكتاب: 210-211 | النوع: مثال
# الكتاب يطلب تجهيز grades.txt بالدرجات أولًا؛ يجهّزه الكود عند غيابه بدرجات الكتاب الخمس.
# تحذير: بعد إلحاق النتيجتين لا تشغّل البرنامج مرة ثانية على الملف نفسه،
# فسيحاول تحويل سطري النتائج إلى أعداد ويتعطل — احذف grades.txt لإعادة التجهيز والتشغيل.

import os

if not os.path.exists('grades.txt'):
    gr = open('grades.txt', 'w')
    gr.write('85\n')
    gr.write('90\n')
    gr.write('93\n')
    gr.write('87\n')
    gr.write('98')
    gr.close()

# قراءة الدرجات سطرًا بسطر وتحويلها إلى أعداد وجمعها
gr = open('grades.txt', 'r')
sumGrades = 0
count = 0
grade = gr.readline()
while grade:
    gradeInt = int(grade)       # تحويل النص المقروء إلى عدد صحيح
    print(gradeInt)
    count = count + 1
    sumGrades = sumGrades + gradeInt
    grade = gr.readline()
gr.close()

# لحساب المعدل يجب حساب المجموع أولًا
average = sumGrades / count
print('The sum is:', sumGrades)         # 453
print('The average is:', average)       # 90.6

# إلحاق النتيجتين بنهاية الملف نفسه (write تكتب نصوصًا فنحوّل بـ str)
sumG = str(sumGrades)
averageG = str(average)
gr = open('grades.txt', 'a')
gr.write('\nThe sum of the grades is: ' + sumG)
gr.write('\nThe average of the grades is: ' + averageG)
gr.close()

# قراءة الملف كاملًا بعد الإلحاق
gr = open('grades.txt', 'r')
print(gr.read())
gr.close()
