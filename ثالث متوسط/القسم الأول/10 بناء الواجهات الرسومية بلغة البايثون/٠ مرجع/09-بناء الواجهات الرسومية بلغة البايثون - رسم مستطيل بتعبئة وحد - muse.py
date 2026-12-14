# الدرس: بناء الواجهات الرسومية بلغة البايثون (ثالث متوسط - القسم الأول)
# المطلوب: رسم مستطيل بتعبئة بيضاء وحد coral بـ create_rectangle على لوحة teal
# صفحة الكتاب: 178 | النوع: مثال
# شغّل الملف لتظهر النافذة، وأغلقها لإنهاء البرنامج

from tkinter import *

window = Tk()
canvas = Canvas(bg="teal", width=600, height=400)
canvas.pack()
# النقطتان: أعلى اليسار (100,150) وأسفل اليمين (400,250)
# fill لون الداخل، وoutline لون الحد، وwidth عرض الحد
canvas.create_rectangle(100, 150, 400, 250, width=3, outline="coral", fill="white")
window.mainloop()
