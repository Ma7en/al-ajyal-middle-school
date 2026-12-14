# الدرس: 13 الرسم باستخدام البرمجة (المهارات الرقمية، الصف الأول المتوسط، القسم الأول)
# المطلوب: رسم خط وكتابة نص «هذا خط» بلون قلم أزرق بمحاذاة وسط وخط calibri 12
# صفحة الكتاب: 157 | النوع: مثال

from turtle import *

miniTurtle = Turtle()

miniTurtle.forward(120)            # رسم خط حتى (120, 0)
miniTurtle.hideturtle()            # إخفاء السلحفاة حتى لا تغطي النص
miniTurtle.pencolor("blue")        # لون القلم — وبالتالي النص — أزرق

# تصحيح عن الكتاب: ترتيب وسيط الخط فيه (12, "calibri") مقلوب،
# والصحيح اسم الخط ثم حجمه: ("calibri", 12)
miniTurtle.write("هذا خط", align="center", font=("calibri", 12))

done()
