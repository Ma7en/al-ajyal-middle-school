# الدرس: بناء الواجهات الرسومية بلغة البايثون (ثالث متوسط - القسم الأول)
# المطلوب: التعامل مع حدث ضغط الفأرة: دالة callback تطبع إحداثيات الضغطة وربطها بـ <Button-1>
# صفحة الكتاب: 175–176 | النوع: مثال
# شغّل الملف لتظهر النافذة، وأغلقها لإنهاء البرنامج

from tkinter import *

window = Tk()

def callback(event):
    # event.x و event.y هما إحداثيات نقطة الضغط
    print("clicked at", event.x, event.y)

canvas = Canvas(bg="teal", width=400, height=400)
canvas.bind("<Button-1>", callback)   # ربط ضغط زر الفأرة الأيسر بالدالة
canvas.pack()
window.mainloop()
