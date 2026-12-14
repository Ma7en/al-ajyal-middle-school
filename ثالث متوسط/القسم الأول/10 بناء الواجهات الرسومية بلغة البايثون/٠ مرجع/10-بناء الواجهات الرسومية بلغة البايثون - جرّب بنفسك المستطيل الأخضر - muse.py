# الدرس: بناء الواجهات الرسومية بلغة البايثون (ثالث متوسط - القسم الأول)
# المطلوب: جرّب بنفسك: مستطيل أخضر التعبئة بلا outline محدد
# صفحة الكتاب: 178 | النوع: تدريب (جرّب بنفسك)
# شغّل الملف لتظهر النافذة، وأغلقها لإنهاء البرنامج

from tkinter import *

window = Tk()
canvas = Canvas(bg="teal", width=600, height=400)
canvas.pack()
# بلا outline فيكون الحد بلون التعبئة نفسه تقريبًا
canvas.create_rectangle(30, 10, 120, 80, width=5, fill="green")
window.mainloop()
