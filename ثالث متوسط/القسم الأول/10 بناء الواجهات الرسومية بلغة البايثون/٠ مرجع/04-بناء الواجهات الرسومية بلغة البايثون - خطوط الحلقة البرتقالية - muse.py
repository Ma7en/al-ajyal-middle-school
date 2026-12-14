# الدرس: بناء الواجهات الرسومية بلغة البايثون (ثالث متوسط - القسم الأول)
# المطلوب: مثال Lines: عشرة خطوط أفقية برتقالية بحلقة for على لوحة darkgreen
# صفحة الكتاب: 174–175 | النوع: مثال
# شغّل الملف لتظهر النافذة، وأغلقها لإنهاء البرنامج

from tkinter import *

window = Tk()
window.title("Lines")          # عنوان النافذة كما في الكتاب
canvas = Canvas(bg="darkgreen", width=600, height=200)
canvas.pack()
# حلقة ترسم 10 خطوط أفقية: يتدرج موضعها (i*15) وعرضها (i)
for i in range(0, 10):
    canvas.create_line(40, i * 15, 500, i * 15, width=i, fill="orange")
window.mainloop()
