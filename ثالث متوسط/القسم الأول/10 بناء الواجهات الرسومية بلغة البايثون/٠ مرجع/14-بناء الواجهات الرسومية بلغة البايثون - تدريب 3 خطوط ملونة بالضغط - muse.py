# الدرس: بناء الواجهات الرسومية بلغة البايثون (ثالث متوسط - القسم الأول)
# المطلوب: تدريب 3: لوحة ترسم خطوطًا ملونة تتغير ألوانها مع كل ضغطة فأرة باستخدام bind وقائمة ألوان
# صفحة الكتاب: 181–182 | النوع: تدريب (نموذج حل)
# شغّل الملف لتظهر النافذة، وأغلقها لإنهاء البرنامج

from tkinter import *

window = Tk()
canvas = Canvas(bg="white", width=600, height=400)
canvas.pack()

colors = ["red", "orange", "green", "blue", "purple"]  # قائمة الألوان بالترتيب
counter = 0                    # عدّاد يحدد اللون التالي
last_x, last_y = 300, 200      # نقطة البداية: منتصف اللوحة

def draw(event):
    global counter, last_x, last_y
    # رسم خط من النقطة السابقة إلى موضع الضغطة باللون التالي
    canvas.create_line(last_x, last_y, event.x, event.y,
                       width=3, fill=colors[counter % len(colors)])
    last_x, last_y = event.x, event.y   # تحديث نقطة البداية
    counter = counter + 1               # الانتقال للون التالي (ويدور بباقي القسمة)

canvas.bind("<Button-1>", draw)  # ربط ضغط الفأرة بدالة الرسم
window.mainloop()
