# الدرس: الملفات (ثالث متوسط - القسم الأول)
# المطلوب: تدريب 4: إنشاء temperature.txt بمتوسطات الحرارة الأسبوعية للرياض في يناير، وحساب المتوسط الشهري وإلحاقه بنهاية الملف
# صفحة الكتاب: 213-214 | النوع: تدريب
# ملحوظة: قيم الحرارة الأسبوعية الأربع نموذجية موثّقة (الكتاب لا يحددها بعينها)،
# ويجهّز الكود الملف عند غيابه حتى يعمل فورًا.
# تحذير: لا تشغّل مرة ثانية على الملف نفسه بعد إلحاق المتوسط — احذف temperature.txt لإعادة التجهيز.

import os

if not os.path.exists('temperature.txt'):
    f = open('temperature.txt', 'w')
    f.write('15\n')     # متوسط الأسبوع الأول (نموذجي)
    f.write('16\n')     # متوسط الأسبوع الثاني (نموذجي)
    f.write('17\n')     # متوسط الأسبوع الثالث (نموذجي)
    f.write('18')       # متوسط الأسبوع الرابع (نموذجي)
    f.close()

# قراءة القيم وتحويلها إلى أعداد وجمعها
f = open('temperature.txt', 'r')
total = 0
count = 0
line = f.readline()
while line:
    temp = float(line)
    print(temp)
    total = total + temp
    count = count + 1
    line = f.readline()
f.close()

# المتوسط الشهري وإلحاقه بنهاية الملف (نحوّله بـ str قبل الكتابة)
average = total / count
print('The average temperature in January is:', average)
f = open('temperature.txt', 'a')
f.write('\nThe average temperature in January is: ' + str(average))
f.close()

# قراءة الملف كاملًا بعد الإلحاق
f = open('temperature.txt', 'r')
print(f.read())
f.close()
