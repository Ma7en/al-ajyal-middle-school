# الدرس: القوائم وصفوف البيانات (ثالث متوسط - القسم الأول)
# المطلوب: إنشاء قائمة مواد من إدخال المستخدم: قائمة فارغة وحلقة for مع append(input()) لثلاث مواد
# صفحة الكتاب: 140–141 | النوع: مثال
# عند إدخال maths ثم physics ثم history تكون النتيجة ['maths', 'physics', 'history']

subjects = []                       # قائمة فارغة نضيف إليها

for i in range(3):                  # ثلاث مرات: i تأخذ 0 ثم 1 ثم 2
    print("type the name of the subject", i)
    subjects.append(input())        # إضافة ما يدخله المستخدم إلى نهاية القائمة

print(subjects)
