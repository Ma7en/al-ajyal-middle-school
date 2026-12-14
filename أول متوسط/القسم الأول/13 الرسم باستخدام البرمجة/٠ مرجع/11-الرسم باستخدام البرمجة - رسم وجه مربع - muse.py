# الدرس: 13 الرسم باستخدام البرمجة (المهارات الرقمية، الصف الأول المتوسط، القسم الأول)
# المطلوب: دمج الأشكال لرسم وجه مربع بعينين دائريتين وأنف عمودي وفم مستطيل
# صفحة الكتاب: 152–160 (تدريب 3) | النوع: تدريب

from turtle import *

miniTurtle = Turtle()

# الوجه: مربع ضلعه 160 من (-80, -80)
miniTurtle.penup()
miniTurtle.goto(-80, -80)
miniTurtle.pendown()
miniTurtle.forward(160)
miniTurtle.left(90)
miniTurtle.forward(160)
miniTurtle.left(90)
miniTurtle.forward(160)
miniTurtle.left(90)
miniTurtle.forward(160)

# العينان: دائرتان نصف قطر كل منهما 15
miniTurtle.penup()
miniTurtle.goto(-40, 25)
miniTurtle.pendown()
miniTurtle.circle(15)
miniTurtle.penup()
miniTurtle.goto(40, 25)
miniTurtle.pendown()
miniTurtle.circle(15)

# الأنف: خط عمودي من (0, 25) إلى (0, -20)
miniTurtle.penup()
miniTurtle.goto(0, 25)
miniTurtle.pendown()
miniTurtle.goto(0, -20)

# الفم: مستطيل 60×15 من (-30, -55)
miniTurtle.penup()
miniTurtle.goto(-30, -55)
miniTurtle.pendown()
miniTurtle.goto(30, -55)
miniTurtle.goto(30, -40)
miniTurtle.goto(-30, -40)
miniTurtle.goto(-30, -55)

miniTurtle.hideturtle()

done()
