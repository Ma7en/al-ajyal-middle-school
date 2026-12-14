# الدرس: 12 الدوال (الصف الثاني المتوسط - القسم الأول)
# المطلوب: تدريب 6: درجات أربع مواد ودالة تحسب اجتياز الفصل بمتوسط أعلى من 12
# صفحة الكتاب: 169–171
# النوع: تدريب
# الدرجات أعداد صحيحة أكبر من 0 وأقل من 21 (من 1 إلى 20)، ومتوسط 12 بالضبط لا يجتاز.


def passed(g1, g2, g3, g4):
    average = (g1 + g2 + g3 + g4) / 4
    return average > 12        # الاجتياز بمتوسط أعلى من 12

grades = []
for subject in range(1, 5):
    grade = int(input("أدخل درجة المادة " + str(subject) + " (من 1 إلى 20): "))
    while grade < 1 or grade > 20:     # التحقق من نطاق الدرجة المسموح
        print("درجة خارج النطاق، أدخل درجة من 1 إلى 20.")
        grade = int(input("أدخل درجة المادة " + str(subject) + " (من 1 إلى 20): "))
    grades.append(grade)

average = sum(grades) / 4
print("المتوسط هو", average)
if passed(grades[0], grades[1], grades[2], grades[3]):
    print("اجتاز الفصل.")
else:
    print("لم يجتز الفصل.")
