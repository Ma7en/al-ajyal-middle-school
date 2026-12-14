# الدرس: القواميس (ثالث متوسط - القسم الأول)
# المطلوب: قاموس ArabGulf مجمّعًا: إنشاؤه بثلاث طرق، والوصول بالمفتاح وبـ get، وkeys وvalues، والحذف بـ del وclear
# صفحة الكتاب: 185-191 | النوع: مثال

# الطريقة الأولى: الإنشاء بالأقواس المتعرجة { } والمفتاح:القيمة بينهما نقطتان رأسيتان
ArabGulf = {'Saudi Arabia': 'Riyadh', 'Oman': 'Muscat', 'Bahrain': 'Manama'}
print(ArabGulf)

# الطريقة الثانية: الإنشاء بأمر dict() والمفتاح بلا مسافات وبلا تنصيص وبينه وبين القيمة =
ArabGulf = dict(SaudiArabia='Riyadh', Oman='Muscat', Bahrain='Manama')
print(ArabGulf)

# الطريقة الثالثة: قاموس فارغ يُعبَّأ من إدخال المستخدم (ثلاثة أزواج)
myDict = dict()
for i in range(3):
    key = input('Enter the key: ')
    value = input('Enter the value: ')
    myDict[key] = value        # الإسناد بمفتاح جديد يضيف عنصرًا
print(myDict)

# الوصول إلى العناصر بالمفتاح داخل قوسين مربعين [ ]
capital1 = ArabGulf['SaudiArabia']
print(capital1)

# الوصول بدالة get()
capital2 = ArabGulf.get('Oman')
print(capital2)

# مفتاح غير موجود: get ترجع None دون أن توقف البرنامج
# (أما ArabGulf['Qatar'] فيوقف البرنامج بخطأ KeyError)
print(ArabGulf.get('Qatar'))

# مفاتيح القاموس وقيمه
k = ArabGulf.keys()
print(k)
v = ArabGulf.values()
print(v)

# حذف عنصر واحد بـ del
del ArabGulf['Oman']
print(ArabGulf)

# حذف جميع العناصر بـ clear() ويبقى القاموس فارغًا { }
ArabGulf.clear()
print(ArabGulf)

# حذف القاموس بأكمله بـ del (طباعته بعدها تعطي NameError)
del ArabGulf
