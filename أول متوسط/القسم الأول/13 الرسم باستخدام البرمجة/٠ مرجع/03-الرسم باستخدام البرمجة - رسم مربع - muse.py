# الدرس: 13 الرسم باستخدام البرمجة (المهارات الرقمية، الصف الأول المتوسط، القسم الأول)
# المطلوب: رسم مربع ضلعه 70 بالتقدم والدوران يسارًا 90 درجة أربع مرات
# صفحة الكتاب: 155 | النوع: مثال

from turtle import *

miniTurtle = Turtle()

# تقدم 70 ثم ادر يسارًا 90 درجة، وكرر أربع مرات
miniTurtle.forward(70)
miniTurtle.left(90)
miniTurtle.forward(70)
miniTurtle.left(90)
miniTurtle.forward(70)
miniTurtle.left(90)
miniTurtle.forward(70)
miniTurtle.left(90)

done()
