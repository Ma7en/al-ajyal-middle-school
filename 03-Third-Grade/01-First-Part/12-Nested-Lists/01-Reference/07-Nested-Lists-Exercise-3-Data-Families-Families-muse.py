# الدرس: القوائم المتداخلة (ثالث متوسط - القسم الأول)
# المطلوب: تدريب 3: قائمة Families (اسم الأب وعدد الذكور وعدد الإناث) وعرض عناصرها بالحلقات المتداخلة وطباعة مجموع الذكور ومجموع الإناث لجميع العوائل
# صفحة الكتاب: 200 | النوع: تدريب
# تصحيح الكتاب: الأسماء في نصه المطبوع بلا علامات تنصيص، وفي الكود يجب أن تكون سلاسل نصية

Families = [['Hamad', 2, 3], ['Jassem', 2, 4], ['Ibrahem', 4, 0]]

# عرض جميع العناصر عنصرًا بعد الآخر بالحلقات المتداخلة
for family in Families:
    for item in family:
        print(item)

# مجموع الذكور (العنصر ذو الفهرس 1) ومجموع الإناث (الفهرس 2) لجميع العوائل
totalMales = 0
totalFemales = 0
for family in Families:
    totalMales = totalMales + family[1]
    totalFemales = totalFemales + family[2]
print('Total males:', totalMales)        # 2+2+4 = 8
print('Total females:', totalFemales)    # 3+4+0 = 7
