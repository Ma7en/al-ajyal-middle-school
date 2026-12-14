# -*- coding: utf-8 -*-
"""
الدرس: التحكم في الروبوت (ثاني متوسط — القسم الثاني، الدرس 09)
المطلوب: تدريب 3 — تعديل مقطع مثال التسارع (مثال 1) حتى يتباطأ الروبوت
         وسرعة بدئه 100.
الصفحة: 363
النوع: تدريب
ملاحظات: الحل: تهيئة speed إلى 100 وتغييرها بمقدار سالب (change speed by -20)
         في نهاية كل حلقة، والمسافة 800 مم كما هي.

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
    robot = Robot()  # شبكة الخريطة Grid Map كما في مثال التسارع

    # لبنة تهيئة: set speed to 100 — سرعة البدء المطلوبة في التدريب
    speed = 100
    monitor("speed", speed)

    speeds_during_drive = []
    # لبنة: تكرار 4 مرات كما في مثال 1
    for repeat_count in range(4):
        print(f"تكرار {repeat_count + 1} من 4:")
        robot.set_drive_velocity(speed)  # اضبط سرعة القيادة إلى قيمة speed
        speeds_during_drive.append(speed)
        robot.drive_for(200)             # تحرك للأمام 200 مم
        # لبنة تغيير بمقدار سالب: change speed by -20 — هنا يحدث التباطؤ
        speed = speed + (-20)
        monitor("speed", speed)

    robot.summary()
    assert speeds_during_drive == [100, 80, 60, 40], speeds_during_drive
    assert speed == 20, speed
    assert robot.total_distance == 800
    print("✓ تحقق: تباطأ الروبوت 100، 80، 60، 40٪ والقيمة النهائية 20 والمسافة 800 مم")


if __name__ == "__main__":
    main()
