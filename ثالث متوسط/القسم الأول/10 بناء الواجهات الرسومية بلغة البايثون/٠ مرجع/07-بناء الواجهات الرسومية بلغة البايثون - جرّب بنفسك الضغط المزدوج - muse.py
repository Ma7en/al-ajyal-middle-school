# الدرس: بناء الواجهات الرسومية بلغة البايثون (ثالث متوسط - القسم الأول)
# المطلوب: جرّب بنفسك: الربط بالضغط المزدوج <Double-Button-1> مع focus_set على لوحة خضراء
# صفحة الكتاب: 176 | النوع: تدريب (جرّب بنفسك)
# شغّل الملف لتظهر النافذة، وأغلقها لإنهاء البرنامج

from tkinter import *

window = Tk()

def callback(event):
    canvas.focus_set()         # جعل اللوحة تستقبل أحداث لوحة المفاتيح أيضًا
    print("clicked at", event.x, event.y)

canvas = Canvas(bg="green", width=400, height=300)
canvas.bind("<Double-Button-1>", callback)  # لا تستجيب إلا للضغط المزدوج
canvas.pack()
window.mainloop()
