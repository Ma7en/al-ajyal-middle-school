# -*- coding: utf-8 -*-
"""
الدرس: التحكم في الروبوت (ثاني متوسط — القسم الثاني، الدرس 09)
المطلوب: أمثلة 2 و3 و4 (برنامج واحد متطور) — عمليات حسابية بمتغيري x وMultiplication
         (6×x وطباعة الناتج)، ثم تكرارها 10 مرات بحلقة repeat، ثم إضافة شرط if
         لطباعة القيم الأقل من 30 فقط.
الصفحة: 347–351
النوع: مثال
ملاحظات: تصحيح موثّق لمثال 4: الشرط «أقل من 30» فتُطبع 6، 12، 18، 24 فقط؛
         30 ليست أقل من 30 فلا تُطبع، ويستمر التكرار دون طباعة حتى 60.
         لا تنسَ زر CLEAR قبل إعادة التشغيل وإلا بقيت رسائل Print Console القديمة.

هذا الملف بديل بايثون مكافئ للبنات VEXcode VR: يعمل فعليًا دون المنصة بمحاكاة بسيطة
للروبوت (موضع X/Y بالمليمتر، زاوية مواجهة، سرعة قيادة، قلم رسم بألوان، مراقبة قيم
المتغيرات وطباعتها) تطبع تتبع الحركة والقيم، والتعليقات تشرح كل لبنة مكافئة.
"""

import math


class Robot:
    """محاكاة بسيطة لروبوت VEXcode VR دون الحاجة إلى المنصة.

    الإحداثيات بالمليمتر: X يمينًا وY لأعلى، والبداية عند المركز (0, 0).
    زاوية المواجهة بالدرجات: 0 = للأعلى (شمالًا)، وتزيد مع الانعطاف يمينًا
    (90 = يمينًا/شرقًا، 180 = لأسفل، 270 = يسارًا/غربًا).
    """

    def __init__(self, x=0, y=0, heading=0):
        self.x = float(x)                 # الموضع X بالمليمتر
        self.y = float(y)                 # الموضع Y بالمليمتر
        self.heading = float(heading) % 360   # اتجاه المواجهة بالدرجات
        self.drive_velocity = 50          # سرعة القيادة الافتراضية 50%
        self.turn_velocity = 50           # سرعة الانعطاف الافتراضية 50%
        self.pen_is_down = False          # القلم مرفوع في البداية
        self.pen_color = "أسود"           # اللون الافتراضي للقلم
        self.segments = []                # مقاطع الرسم: (اللون، الطول، من، إلى)
        self.total_distance = 0.0
        print(f"البداية: X={self._fmt(self.x)} ، Y={self._fmt(self.y)} ، "
              f"المواجهة={self._fmt(self.heading)} درجة")

    @staticmethod
    def _fmt(value):
        value = round(value, 1)
        return f"{0.0 if value == 0 else value:.1f}"

    def position(self):
        # تقريب يزيل بقايا الحساب العشري (مثل 1e-14) دون أن يغيّر الموضع فعليًا
        return (round(self.x, 6) + 0.0, round(self.y, 6) + 0.0)

    def set_drive_velocity(self, percent):
        """لبنة: اضبط سرعة القيادة إلى (٪) — drivetrain.set_drive_velocity."""
        self.drive_velocity = percent
        print(f"اضبط سرعة القيادة إلى {percent}%")

    def drive_for(self, distance_mm, direction="forward"):
        """لبنة: تحرك للأمام/للخلف (مسافة بالمليمتر) — drivetrain.drive_for."""
        signed = distance_mm if direction == "forward" else -distance_mm
        start = (self.x, self.y)
        rad = math.radians(self.heading)
        self.x += signed * math.sin(rad)
        self.y += signed * math.cos(rad)
        self.total_distance += abs(distance_mm)
        label = "للأمام" if direction == "forward" else "للخلف"
        note = ""
        if self.pen_is_down:
            self.segments.append((self.pen_color, abs(distance_mm), start, (self.x, self.y)))
            note = f" [رسم بالقلم: {self.pen_color}]"
        print(f"تحرك {label} {distance_mm} مم بسرعة قيادة {self.drive_velocity}%: "
              f"({self._fmt(start[0])}, {self._fmt(start[1])}) ← "
              f"({self._fmt(self.x)}, {self._fmt(self.y)}){note}")

    def turn_for(self, degrees, direction="right"):
        """لبنة: انعطف يمينًا/يسارًا (زاوية بالدرجات) — drivetrain.turn_for."""
        self.heading = (self.heading + (degrees if direction == "right" else -degrees)) % 360
        label = "يمينًا" if direction == "right" else "يسارًا"
        print(f"انعطف {label} {degrees} درجة: المواجهة الآن {self._fmt(self.heading)} درجة")

    def wait(self, amount, unit="ثانية"):
        """لبنة: الانتظار — في المحاكاة نطبعها دون تأخير فعلي."""
        print(f"الانتظار {amount} {unit}")

    def print_block(self, message):
        """لبنة: اطبع (رسالة) في وحدة تحكم العرض Print Console."""
        print(f"[وحدة تحكم العرض] {message}")

    def pen_down(self):
        """لبنة: نقل القلم أسفل — يبدأ الرسم أثناء الحركة."""
        self.pen_is_down = True
        print(f"نقل القلم أسفل (اللون: {self.pen_color}) — يبدأ الرسم")

    def pen_up(self):
        """لبنة: نقل القلم فوق — يتوقف الرسم أثناء الحركة."""
        self.pen_is_down = False
        print("نقل القلم فوق — يتوقف الرسم")

    def set_pen_color(self, color):
        """لبنة: اضبط القلم على اللون."""
        self.pen_color = color
        print(f"اضبط القلم على اللون {color}")

    def summary(self):
        print("-" * 60)
        print(f"الموضع النهائي: X={self._fmt(self.x)} ، Y={self._fmt(self.y)}")
        print(f"زاوية المواجهة: {self._fmt(self.heading)} درجة")
        print(f"المسافة الكلية المقطوعة: {self._fmt(self.total_distance)} مم")
        if self.segments:
            by_color = {}
            for color, length, _a, _b in self.segments:
                by_color[color] = by_color.get(color, 0) + length
            details = "، ".join(f"{c}: {self._fmt(v)} مم" for c, v in by_color.items())
            print(f"مقاطع الرسم بالقلم: {len(self.segments)} مقطعًا ({details})")


def monitor(name, value):
    """محاكاة وحدة مراقبة التحكم Monitor Console: عرض قيمة المتغير الحالية."""
    print(f"[مراقبة التحكم] {name} = {value}")


def main():
    robot = Robot()  # الروبوت لا يتحرك هنا؛ العمل على المتغيرات والطباعة والمراقبة

    print("=== مثال 2: عملية حسابية واحدة ===")
    # لبنتا تهيئة: set x to 2 ثم set Multiplication to (6 × x) من فئة Operators
    x = 2
    multiplication = 6 * x
    monitor("x", x)
    monitor("Multiplication", multiplication)
    robot.print_block(multiplication)  # لبنة: اطبع قيمة Multiplication
    assert multiplication == 12

    print("=== مثال 3: تكرار العملية 10 مرات ===")
    x = 0  # لبنة تهيئة: set x to 0
    printed = []
    # لبنة: تكرار 10 مرات (repeat) — الزيادة تسبق الضرب فتصبح x من 1 إلى 10
    for repeat_count in range(10):
        x = x + 1                    # لبنة: change x by 1 (عملية حسابية)
        multiplication = 6 * x       # لبنة تهيئة: set Multiplication to (6 × x)
        monitor("x", x)
        monitor("Multiplication", multiplication)
        robot.print_block(multiplication)  # اطبع ثم انتقل المؤشر للصف التالي
        printed.append(multiplication)
    assert printed == [6, 12, 18, 24, 30, 36, 42, 48, 54, 60], printed
    assert x == 10 and multiplication == 60

    print("=== مثال 4: إضافة شرط if لطباعة الأقل من 30 فقط ===")
    x = 0
    printed = []
    for repeat_count in range(10):
        x = x + 1
        multiplication = 6 * x
        # لبنة: إذا (Multiplication < 30) من فئتي Control وOperators
        if multiplication < 30:
            robot.print_block(multiplication)
            printed.append(multiplication)
        else:
            print(f"(لا طباعة: {multiplication} ليست أقل من 30)")
    assert printed == [6, 12, 18, 24], printed
    print("✓ تحقق: مثال 2 طبع 12، ومثال 3 طبع 6..60، ومثال 4 طبع 6، 12، 18، 24 فقط")


if __name__ == "__main__":
    main()
