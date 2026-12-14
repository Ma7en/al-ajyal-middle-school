# -*- coding: utf-8 -*-
"""
الدرس: البرمجة التركيبية (ثاني متوسط — القسم الثاني، الدرس 10)
المطلوب: تدريب 3 — سلسلة مربعات على القطر بعنصر برمجة جديد مع معامل إدخال لطول الجانب side لقيمتين مختلفتين: 9 مربعات جانبها 200، ثم 4 مربعات جانبها 400، في ملعب Grid Map.
الصفحة: 388–390 (تدريب 3)
النوع: تدريب
ملاحظات: العنصر يرسم مربعًا ثم ينتقل بالقلم لأعلى إلى قمة المربع التالي على القطر دون خط زائد؛ الامتداد الكلي 1800 مم في السلسلة الأولى و1600 في الثانية فيتسع له الملعب. المعامل side يستبدل كل مواضع الطول الثابت.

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


# تعريف العنصر define SquareStep مع معامل إدخال رقمي side (طول جانب المربع)
def square_step(robot, side):
    robot.pen_down()                  # لبنة: قل القلم لأسفل لبدء رسم المربع
    # لبنة: تكرار 4 مرات — أضلاع المربع الأربعة، ويعود الروبوت لنقطة بدايته واتجاهه
    for _ in range(4):
        robot.drive_for(side)         # لبنة: تحرك إلى الأمام (side) مم
        robot.turn_for(90, "right")   # لبنة: انعطف يمينًا 90 درجة
    # الانتقال لقمة المربع التالي على القطر دون رسم خط زائد
    robot.pen_up()                    # لبنة: قل القلم لأعلى
    robot.drive_for(side)             # لبنة: تحرك إلى الأمام (side) مم
    robot.turn_for(90, "right")       # لبنة: انعطف يمينًا 90 درجة
    robot.drive_for(side)             # لبنة: تحرك إلى الأمام (side) مم
    robot.turn_for(90, "left")        # لبنة: انعطف يسارًا 90 درجة — تعود المواجهة للأعلى


def run_series(count, side):
    """الرئيس: خصائص قلم خضراء ثم تكرار العنصر بقيمة إدخال side."""
    # تبدأ السلسلة من ركن يجعل امتدادها الكلي داخل الملعب ومتمركزًا على القطر
    start = -count * side / 2
    robot = Robot(x=start, y=start, heading=0)
    robot.set_pen_color("أخضر")       # لبنة: اضبط القلم على اللون أخضر
    robot.set_pen_width("متوسط")      # لبنة: اضبط عرض القلم على متوسط
    # لبنة: تكرار (count) مرة، وداخلها استدعاء العنصر بقيمة side
    for n in range(1, count + 1):
        print(f"مربع {n} من {count} (طول الجانب {side}):")
        square_step(robot, side)      # لبنة: SquareStep بقيمة إدخال side
        # بعد كل عنصر يتقدم الروبوت قطريًا بمقدار (side, side) ومواجهته للأعلى
        assert robot.position() == (start + n * side, start + n * side), robot.position()
        assert robot.heading == 0
    robot.summary()
    assert len(robot.segments) == count * 4  # 4 أضلاع مرسومة لكل مربع، والانتقال بلا رسم
    print(f"✓ سلسلة {count} مربعات جانبها {side}: امتداد قطري كلي {count * side} مم، وكل مربع يبدأ من قمة سابقه على القطر")
    return robot


def main():
    # الصورة 1: تكرار 9 مع side تساوي 200 (قبل إضافة المعامل كان الطول ثابتًا 200)
    print("=== السلسلة الأولى: 9 مربعات جانبها 200 ===")
    run_series(9, 200)
    # الصورة 2: بعد إضافة مدخل رقم side — تكرار 4 مع side تساوي 400 دون تعديل بنية التعريف
    print("\n=== السلسلة الثانية: 4 مربعات جانبها 400 ===")
    run_series(4, 400)
    print("✓ تحقق: العنصر نفسه رسم السلسلتين على القطر؛ تغيّرت قيمة المعامل وعدد التكرار فقط")


if __name__ == "__main__":
    main()
