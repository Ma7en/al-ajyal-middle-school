# الدرس: 13 الرسم باستخدام البرمجة (المهارات الرقمية، الصف الأول المتوسط، القسم الأول)
# المطلوب: إنشاء مربع والنص الذي بداخله «هذا مربع»
# صفحة الكتاب: 157 (جرّب بنفسك) | النوع: تدريب

from turtle import *

miniTurtle = Turtle()

# رسم مربع ضلعه 140
miniTurtle.forward(140)
miniTurtle.left(90)
miniTurtle.forward(140)
miniTurtle.left(90)
miniTurtle.forward(140)
miniTurtle.left(90)
miniTurtle.forward(140)

# الانتقال بالقلم المرفوع إلى منتصف المربع تقريبًا وكتابة النص
miniTurtle.penup()
miniTurtle.goto(70, 55)
miniTurtle.write("هذا مربع", align="center", font=("calibri", 12))
miniTurtle.hideturtle()

done()
