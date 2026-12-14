# الدرس: 13 الرسم باستخدام البرمجة (المهارات الرقمية، الصف الأول المتوسط، القسم الأول)
# المطلوب: رسم أشكال خاصة بالطالب بالجمع بين دوال الحركة والدوران وإضافة قيم داخل الأقواس
# صفحة الكتاب: 152–160 (تدريب 2) | النوع: تدريب

from turtle import *

# نموذج لشكل خاص (بيت) يمكن للطالب تعديل قيمه داخل الأقواس
# أو استبداله بشكله الخاص؛ المهم الجمع بين الحركة والدوران ورفع القلم
miniTurtle = Turtle()

# جسم البيت: مربع ضلعه 120
miniTurtle.forward(120)
miniTurtle.left(90)
miniTurtle.forward(120)
miniTurtle.left(90)
miniTurtle.forward(120)
miniTurtle.left(90)
miniTurtle.forward(120)

# السقف: مثلث فوق المربع
miniTurtle.penup()
miniTurtle.goto(0, 120)
miniTurtle.pendown()
miniTurtle.goto(60, 180)
miniTurtle.goto(120, 120)

# الباب: مستطيل في أسفل البيت
miniTurtle.penup()
miniTurtle.goto(45, 0)
miniTurtle.pendown()
miniTurtle.goto(45, 60)
miniTurtle.goto(75, 60)
miniTurtle.goto(75, 0)

# الشمس: دائرة بجانب البيت
miniTurtle.penup()
miniTurtle.goto(170, 150)
miniTurtle.pendown()
miniTurtle.circle(30)

miniTurtle.hideturtle()

done()
