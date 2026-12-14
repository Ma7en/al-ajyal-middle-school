# الدرس: القوائم وصفوف البيانات (ثالث متوسط - القسم الأول)
# المطلوب: قائمة grades والدوال الجاهزة ودوال القائمة مجمّعة: len وsum وmax وmin ثم append وremove وcount وsort وreverse وclear مع تتبّع حالة القائمة
# صفحة الكتاب: 137–141 | النوع: مثال
# ملحوظة: أمثلة الكتاب لدوال القائمة تبدأ كلها من القائمة نفسها [89, 88, 98, 95]،
# لذلك نعيد إنشاء grades قبل كل مثال حتى تطابق النواتج الكتاب.

grades = [89, 88, 98, 95]

# الدوال الجاهزة مع القوائم
# تصحيح على الكتاب (ص137): len() ترجع عدد عناصر القائمة أو حروف النص،
# وليست «عدد خانات متغير رقمي»؛ فالأعداد لا طول لها وlen(1234) يعطي خطأ.
gradesItems = len(grades)
print("The number of elements in grades is:", gradesItems)

myGrades = sum(grades)          # مجموع العناصر (قيم عددية فقط)
print("The sum of the grades is:", myGrades)

maxGrade = max(grades)          # أكبر عنصر
print("The maximum grade is:", maxGrade)

minGrade = min(grades)          # أدنى عنصر
print("The minimum grade is:", minGrade)

# append: إضافة عنصر إلى نهاية القائمة
grades = [89, 88, 98, 95]
grades.append(100)
grades.append(73)
print(grades)                   # [89, 88, 98, 95, 100, 73]

# remove: إزالة عنصر من القائمة
grades = [89, 88, 98, 95]
grades.append(100)
grades.remove(88)
print(grades)                   # [89, 98, 95, 100]

# count: عدد مرات ظهور عنصر داخل القائمة
grades = [89, 88, 98, 95]
grades.append(88)
y = grades.count(88)
print(grades)                   # [89, 88, 98, 95, 88]
print(y)                        # 2

# sort: ترتيب العناصر تصاعديًا
# تصحيح على الكتاب (ص140): عنوانا listName.sort(x) وlistName.reverse(x)
# لا يأخذان وسيطًا؛ تُستدعيان هكذا: grades.sort() وgrades.reverse()
grades = [89, 88, 98, 95]
grades.append(100)
grades.remove(88)
grades.sort()
print(grades)                   # [89, 95, 98, 100]

# reverse: عكس ترتيب العناصر الحالي
# تصحيح على الكتاب (ص139): reverse() تعكس الترتيب الحالي فقط ولا ترتب تنازليًا،
# فالناتج [100, 95, 98, 89] وليس [100, 98, 95, 89].
grades = [89, 88, 98, 95]
grades.append(100)
grades.remove(88)
grades.reverse()
print(grades)                   # [100, 95, 98, 89]

# clear: إزالة كافة العناصر من القائمة
grades = [89, 88, 98, 95]
grades.append(100)
grades.remove(88)
grades.clear()
print(grades)                   # []
