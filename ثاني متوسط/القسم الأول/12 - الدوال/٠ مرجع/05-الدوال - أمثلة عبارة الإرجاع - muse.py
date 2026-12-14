# الدرس: 12 الدوال (الصف الثاني المتوسط - القسم الأول)
# المطلوب: عبارة الإرجاع return: الدالة squareRoot لإعادة مربع عدد، والدالة maximum لإعادة الأكبر
# صفحة الكتاب: 165–166
# النوع: مثال
# تنبيه: اسم squareRoot مضلل؛ الجسم يحسب a*a أي المربع لا الجذر، والأصح square.
# والدالة بلا return لا «لا تعيد شيئًا» بل تعيد None كما في آخر الملف.


# الدالة تعيد قيمة بـ return فيخزنها المقطع الرئيس ويستخدمها
def squareRoot(a):
    return a * a       # تعيد مربع القيمة الممررة وتنهي الدالة

finalNumber = squareRoot(5)
print(finalNumber)     # يطبع 25

# maximum تعيد الأكبر من رقمين (ونصًا عند التساوي)
def maximum(x, y):
    if x > y:
        return x
    elif x == y:
        return "الأرقام متساوية."
    else:
        return y

print(maximum(2, 3))   # يطبع 3

# دالة بلا return تعيد None
def no_return():
    print("دالة بلا عبارة إرجاع")

print(no_return())     # يطبع رسالة الدالة ثم None
