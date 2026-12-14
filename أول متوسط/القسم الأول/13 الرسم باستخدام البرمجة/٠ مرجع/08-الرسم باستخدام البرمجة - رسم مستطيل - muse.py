# الدرس: 13 الرسم باستخدام البرمجة (المهارات الرقمية، الصف الأول المتوسط، القسم الأول)
# المطلوب: جعل السلحفاة ترسم مستطيلًا
# صفحة الكتاب: 155 (جرّب بنفسك) | النوع: تدريب

from turtle import *

miniTurtle = Turtle()

# المستطيل: الأضلاع المتقابلة متساوية (120 و70)، والدوران 90 درجة
miniTurtle.forward(120)
miniTurtle.left(90)
miniTurtle.forward(70)
miniTurtle.left(90)
miniTurtle.forward(120)
miniTurtle.left(90)
miniTurtle.forward(70)

done()
