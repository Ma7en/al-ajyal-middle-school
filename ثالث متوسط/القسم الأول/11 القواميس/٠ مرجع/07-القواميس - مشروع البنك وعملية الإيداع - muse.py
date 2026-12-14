# الدرس: القواميس (ثالث متوسط - القسم الأول)
# المطلوب: مشروع البنك: قاموس bankInfo (رقم الحساب مفتاحًا وقائمة [الاسم، الرصيد] قيمة) وعملية إيداع
# صفحة الكتاب: 191-192 | النوع: مثال
# جرّب: رقم الحساب 123 ومبلغ الإيداع 2000 فيصبح الرصيد 17000.0

# رقم الحساب قيمة فريدة فهو المفتاح، والقيمة قائمة [الاسم، الرصيد]
bankInfo = {123: ['Ali', 15000], 444: ['Fahd', 13000], 888: ['Khalid', 11000]}
print('Bank info state:', bankInfo)

accountNo = int(input('Enter an account number: '))   # المفاتيح أعداد فتُقرأ بـ int
account = bankInfo.get(accountNo)                     # قائمة [الاسم، الرصيد] لهذا الحساب
# تصحيح تعليق الكتاب المضطرب: account[0] هو الاسم وaccount[1] هو الرصيد
balance = account[1]

amount = float(input('Enter amount to be deposited: '))
newBalance = balance + amount
account[1] = newBalance     # تحديث الرصيد داخل القاموس نفسه
# الرصيد الجديد عشري (17000.0) لأن المبلغ قُرئ بـ float
print('Bank info state:', bankInfo)
