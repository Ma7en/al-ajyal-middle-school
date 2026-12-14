# الدرس: 13 الرسم باستخدام البرمجة (المهارات الرقمية، الصف الأول المتوسط، القسم الأول)
# المطلوب: رسم مثلث متطابق الأضلاع ضلعه 100 بالدوران 120 درجة
# صفحة الكتاب: 156 | النوع: مثال

from turtle import *

miniTurtle = Turtle()

# الدوران الخارجي للمثلث 120 درجة (360 ÷ 3) لا 60
miniTurtle.forward(100)
miniTurtle.left(120)
miniTurtle.forward(100)
miniTurtle.left(120)
miniTurtle.forward(100)

done()
