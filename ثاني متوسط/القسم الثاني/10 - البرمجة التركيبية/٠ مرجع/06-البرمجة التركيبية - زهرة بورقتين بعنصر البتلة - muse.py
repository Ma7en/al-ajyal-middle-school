# -*- coding: utf-8 -*-
"""
الدرس: البرمجة التركيبية (ثاني متوسط — القسم الثاني، الدرس 10)
المطلوب: تدريب 4 — زهرة بورقتين خضراوين باستخدام عنصر Petal نفسه بمعامل طول الجانب، مع ضبط لون القلم في المقطع الرئيس فقط (بتلات حمراء وورقتان خضراوان أكبر).
الصفحة: 388–390 (تدريب 4)
النوع: تدريب
ملاحظات: تعريف Petal هنا بلا لون قلم (خلاف مثال 2) حتى يقرر الرئيس اللون: أحمر للبتلات وأخضر للورقتين؛ العنصر نفسه بالمعامل يرسم البتلات والورقتين، واللون والحجم والاتجاه قرارات الرئيس.

هذا الملف بديل بايثون مكافئ للبنات VEXcode VR: يعمل فعليًا دون المنصة بمحاكاة بسيطة
للروبوت (موضع X/Y بالمليمتر، زاوية مواجهة، قلم رسم بألوان وعروض) تطبع تتبع الحركة
والمواضع النهائية، والتعليقات تشرح كل لبنة مكافئة. عنصر البرمجة الجديد My Block
في الكتاب يقابله هنا تعريف دالة (define) واستدعاؤها كلبنة واحدة في المقطع الرئيس.
"""

import math


class Robot:
    """محاكاة بسيطة لروبوت VEXcode VR دون الحاجة إلى المنصة.

    الإحداثيات بالمليمتر: X يمينًا وY لأعلى، ومركز الساحة (0, 0).
    زاوية المواجهة بالدرجات: 0 = للأعلى (شمالًا)، وتزيد مع الانعطاف يمينًا
    (90 = يمينًا/شرقًا، 180 = لأسفل، 270 = يسارًا/غربًا).
    """

    def __init__(self, x, y, heading=0):
        self.x = float(x)                 # الموضع X بالمليمتر
        self.y = float(y)                 # الموضع Y بالمليمتر
        self.heading = float(heading) % 360   # زاوية المواجهة بالدرجات
        self.pen_is_down = False          # القلم مرفوع في البداية
        self.pen_color = "أسود"           # اللون الافتراضي للقلم
        self.pen_width = "متوسط"          # عرض القلم الافتراضي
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

    # --- لبنات الحركة (Drivetrain) ---
    def drive_for(self, distance_mm, direction="forward"):
        """لبنة: تحرك إلى الأمام/الخلف (مسافة بالمليمتر) — drive for."""
        signed = distance_mm if direction == "forward" else -distance_mm
        start = (self.x, self.y)
        rad = math.radians(self.heading)
        self.x += signed * math.sin(rad)
        self.y += signed * math.cos(rad)
        self.total_distance += abs(distance_mm)
        label = "إلى الأمام" if direction == "forward" else "إلى الخلف"
        note = ""
        if self.pen_is_down:
            self.segments.append((self.pen_color, abs(distance_mm), start, (self.x, self.y)))
            note = f" [رسم بالقلم: {self.pen_color}، {self.pen_width}]"
        print(f"تحرك {label} {distance_mm} مم: "
              f"({self._fmt(start[0])}, {self._fmt(start[1])}) ← "
              f"({self._fmt(self.x)}, {self._fmt(self.y)}){note}")

    def turn_for(self, degrees, direction="right"):
        """لبنة: انعطف يمينًا/يسارًا (زاوية بالدرجات) — turn for."""
        self.heading = (self.heading + (degrees if direction == "right" else -degrees)) % 360
        label = "يمينًا" if direction == "right" else "يسارًا"
        print(f"انعطف {label} {degrees} درجة: المواجهة الآن {self._fmt(self.heading)} درجة")

    # --- لبنات القلم ---
    def pen_down(self):
        """لبنة: قل القلم لأسفل (pen down) — يبدأ الرسم أثناء الحركة."""
        self.pen_is_down = True
        print(f"قل القلم لأسفل (اللون: {self.pen_color}، العرض: {self.pen_width}) — يبدأ الرسم")

    def pen_up(self):
        """لبنة: قل القلم لأعلى (pen up) — يتوقف الرسم أثناء الانتقال."""
        self.pen_is_down = False
        print("قل القلم لأعلى — يتوقف الرسم")

    def set_pen_color(self, color):
        """لبنة: اضبط القلم على اللون (set pen color)."""
        self.pen_color = color
        print(f"اضبط القلم على اللون {color}")

    def set_pen_width(self, width):
        """لبنة: اضبط عرض القلم (set pen width)."""
        self.pen_width = width
        print(f"اضبط عرض القلم على {width}")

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


# تعريف العنصر define Petal مع معامل side — وبلا لون قلم عمدًا:
# لو بقي اللون الأحمر داخل التعريف لما أمكن تلوين الورقتين بالأخضر من الرئيس.
def petal(robot, side):
    robot.set_pen_width("نحيف للغاية")  # لبنة: اضبط عرض القلم على نحيف للغاية (extra thin)
    robot.pen_down()                  # لبنة: قل القلم لأسفل
    # لبنة: تكرار 3 مرات — ثلاثة أضلاع من البتلة/الورقة
    for _ in range(3):
        robot.drive_for(side)         # لبنة: تحرك إلى الأمام (Petal side length) مم
        robot.turn_for(30, "right")   # لبنة: انعطف يمينًا 30 درجة
    robot.turn_for(90, "right")       # لبنة: انعطف يمينًا 90 درجة
    # لبنة: تكرار 3 مرات — ثلاثة أضلاع أخرى فتنغلق البتلة/الورقة عند المركز
    for _ in range(3):
        robot.drive_for(side)         # لبنة: تحرك إلى الأمام (Petal side length) مم
        robot.turn_for(30, "right")   # لبنة: انعطف يمينًا 30 درجة


def main():
    robot = Robot(x=0, y=0, heading=0)   # مركز قماش الفن Art Canvas

    # الرئيس يضبط لون القلم: أحمر للبتلات
    robot.set_pen_color("أحمر")       # لبنة: اضبط القلم على اللون أحمر (في الرئيس فقط)
    # لبنة: تكرار 12 مرة (Petal بقيمة 180 ثم انعطف يمينًا 120 درجة)
    for n in range(1, 13):
        print(f"بتلة حمراء {n} من 12:")
        petal(robot, 180)             # لبنة: Petal بقيمة إدخال 180
        robot.turn_for(120, "right")  # لبنة: انعطف يمينًا 120 درجة
        assert robot.position() == (0.0, 0.0), (n, robot.position())
    assert robot.heading == 0         # اكتملت الزهرة وعادت المواجهة للأعلى

    # الرئيس يبدّل اللون إلى أخضر ويوجّه الروبوت نحو الأسفل لرسم الورقتين
    robot.set_pen_color("أخضر")       # لبنة: اضبط القلم على اللون أخضر (في الرئيس فقط)
    # توجيه لورقة تمتد للأسفل واليسار: مواجهة 195 درجة تجعل امتداد البتلة نحو 225 درجة
    robot.turn_for(165, "left")       # لبنة: انعطف يسارًا 165 درجة (المواجهة الآن 195)
    print("ورقة خضراء أولى (للأسفل واليسار):")
    petal(robot, 300)                 # لبنة: Petal بقيمة إدخال أكبر 300 — الورقة أكبر من البتلة
    assert robot.position() == (0.0, 0.0)
    # بعد الورقة الأولى صارت المواجهة 105 درجات تلقائيًا، وهي توجيه الورقة الثانية
    # الممتدة للأسفل واليمين (نحو 135 درجة) دون انعطاف إضافي
    assert robot.heading == 105, robot.heading
    print("ورقة خضراء ثانية (للأسفل واليمين):")
    petal(robot, 300)                 # لبنة: Petal بقيمة إدخال 300 مرة أخرى
    assert robot.position() == (0.0, 0.0)

    robot.summary()
    red = [s for s in robot.segments if s[0] == "أحمر"]
    green = [s for s in robot.segments if s[0] == "أخضر"]
    assert len(red) == 12 * 6 and len(green) == 2 * 6
    print("✓ تحقق: 12 بتلة حمراء بطول 180 وورقتان خضراوان بطول 300 بالعنصر نفسه؛ اللون من الرئيس والحجم من المعامل")


if __name__ == "__main__":
    main()
