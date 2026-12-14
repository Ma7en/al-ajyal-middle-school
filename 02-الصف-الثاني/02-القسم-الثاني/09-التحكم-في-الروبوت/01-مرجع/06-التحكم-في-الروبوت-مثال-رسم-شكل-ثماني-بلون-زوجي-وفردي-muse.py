# -*- coding: utf-8 -*-
"""
الدرس: التحكم في الروبوت (ثاني متوسط — القسم الثاني، الدرس 09)
المطلوب: مثال 7 — رسم شكل ثماني في قماش الفن Art Canvas بمسافة سفر 300 وانعطاف 45
         وتغيير لون القلم أسود/أحمر بحسب زوجية أو فردية العداد بلبنة باقي القسمة.
الصفحة: 355–356
النوع: مثال
ملاحظات: باقي قسمة العدد الفردي على 2 دائمًا 1، والزوجي لا باقي له (0).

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
    robot = Robot()  # ملعب قماش الفن Art Canvas

    travel_distance = 300   # set Travel_distance to 300
    turn = 45               # set Turn to 45
    counter = 0             # set Counter to 0

    robot.pen_down()
    # لبنة: تكرار حتى (Counter = 8)
    while not counter == 8:
        # لبنة: ما تبقى من (Counter / 2) من فئة Operators
        remainder = counter % 2
        print(f"ضلع {counter + 1} (Counter = {counter}، باقي القسمة على 2 = {remainder}):")
        # لبنة: إذا كان الباقي = 0 فالعداد زوجي واللون أسود، وإلا فردي واللون أحمر
        if remainder == 0:
            robot.set_pen_color("أسود")
        else:
            robot.set_pen_color("أحمر")
        robot.drive_for(travel_distance)
        robot.turn_for(turn, "right")
        counter = counter + 1
        monitor("Counter", counter)
    robot.pen_up()

    robot.summary()
    colors = [c for c, _l, _a, _b in robot.segments]
    assert colors == ["أسود", "أحمر"] * 4, colors
    assert len(robot.segments) == 8 and counter == 8
    assert robot.position() == (0.0, 0.0), robot.position()
    assert robot.heading == 0  # 8 انعطافات × 45 = 360 درجة
    print("✓ تحقق: أُغلق الثماني عند البداية وتناوبت ألوان الأضلاع أسود/أحمر")


if __name__ == "__main__":
    main()
