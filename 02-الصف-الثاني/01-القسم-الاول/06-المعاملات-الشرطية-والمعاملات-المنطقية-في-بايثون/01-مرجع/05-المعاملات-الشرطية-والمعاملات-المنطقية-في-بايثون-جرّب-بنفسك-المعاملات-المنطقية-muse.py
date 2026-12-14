# الدرس: المعاملات الشرطية والمعاملات المنطقية في بايثون (ثاني متوسط — القسم الأول)
# المطلوب: «جرّب بنفسك»: التعبير (a or b) and (not c) بحالتين
# صفحة الكتاب: 112–118 — تدريب
# قاعدة: طرف واحد خطأ يُسقط and، وطرف واحد صواب يُنقذ or.

# الحالة الأولى
a = True
b = False
c = False
z = (a or b) and (not c)
print(z)  # الناتج: True لأن (True or False) = True و(not False) = True

# الحالة الثانية
a = True
b = True
c = True
z = (a or b) and (not c)
print(z)  # الناتج: False لأن (not True) = False فتسقط and كلها
