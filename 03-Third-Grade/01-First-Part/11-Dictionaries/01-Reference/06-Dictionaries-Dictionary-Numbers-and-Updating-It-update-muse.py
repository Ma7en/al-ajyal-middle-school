# الدرس: القواميس (ثالث متوسط - القسم الأول)
# المطلوب: قاموس id_numbers ودالة update: إضافة عنصر جديد وتحديث قيمة مفتاح موجود
# صفحة الكتاب: 189 | النوع: مثال

id_numbers = {'Khalid': 154327, 'Saad': 154876, 'Hamad': 164523}
print(id_numbers)

# update بمفتاح جديد: يُضاف عنصر رابع
id_numbers.update({'Ahmed': 174527})
print(id_numbers)

# update بمفتاح موجود: تتحدث قيمته فقط دون زيادة العدد
id_numbers.update({'Saad': 154651})
print(id_numbers)
