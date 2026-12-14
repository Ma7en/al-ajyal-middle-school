# -*- coding: utf-8 -*-
"""
الدرس: البرمجة التركيبية (ثاني متوسط — القسم الثاني، الدرس 10)
المطلوب: مثال 2 المتسلسل في VEXcode VR — رسم زهرة من 12 بتلة بعنصر Petal في قماش الفن Art Canvas، ثم إضافة معامل إدخال رقمي لطول جانب البتلة ورسم زهرتين متداخلتين (100 و270) وزهرتين مختلفتي الحجم في مكانين مختلفين (100 و200).
الصفحة: 370–387
النوع: مثال
ملاحظات: البتلة ستة أضلاع متساوية تنغلق عائدة لبدايتها ويتغير الاتجاه بعدها 270 درجة، فيعوّض الرئيس بانعطاف يمين 120 فيكون الصافي 30 درجة لكل بتلة، و12×30=360 فتنغلق الزهرة. المعامل يوضع في موضعي الطول الثابت 180 معًا.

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


# تعريف العنصر define Petal مع معامل إدخال رقمي (add a number input)
# اسمه في الكتاب Petal side length، وهنا المعامل side: قيمة واحدة تغيّر حجم البتلة
# دون تعديل التعريف، وتُستخدم في موضعي الطول الثابت 180 معًا حتى لا تتشوه البتلة.
def petal(robot, side):
    robot.set_pen_color("أحمر")       # لبنة: اضبط القلم على اللون أحمر
    robot.set_pen_width("نحيف للغاية")  # لبنة: اضبط عرض القلم على نحيف للغاية (extra thin)
    robot.pen_down()                  # لبنة: قل القلم لأسفل
    # لبنة: تكرار 3 مرات — ثلاثة أضلاع من البتلة
    for _ in range(3):
        robot.drive_for(side)         # لبنة: تحرك إلى الأمام (Petal side length) مم
        robot.turn_for(30, "right")   # لبنة: انعطف يمينًا 30 درجة
    robot.turn_for(90, "right")       # لبنة: انعطف يمينًا 90 درجة (انعطاف أكبر لنصف البتلة الثاني)
    # لبنة: تكرار 3 مرات — ثلاثة أضلاع أخرى فتنغلق البتلة عند نقطة بدايتها
    for _ in range(3):
        robot.drive_for(side)         # لبنة: تحرك إلى الأمام (Petal side length) مم
        robot.turn_for(30, "right")   # لبنة: انعطف يمينًا 30 درجة


def draw_flower(robot, side):
    """الرئيس: تكرار 12 مرة (Petal ثم انعطف يمينًا 120 درجة) لزهرة كاملة."""
    center = robot.position()
    heading_before = robot.heading
    # لبنة: تكرار 12 مرة من فئة التحكم
    for n in range(1, 13):
        print(f"بتلة {n} من 12 (طول الجانب {side}):")
        petal(robot, side)            # لبنة: Petal بقيمة إدخال side
        robot.turn_for(120, "right")  # لبنة: انعطف يمينًا 120 درجة لموضع البتلة التالية
        # كل بتلة تنغلق عند المركز نفسه
        assert robot.position() == center, (n, robot.position(), center)
    # صافي دوران كل بتلة 30 درجة، و12 بتلة = 360 فتعود المواجهة كما بدأت
    assert robot.heading == heading_before
    print(f"✓ زهرة 12 بتلة بطول جانب {side} انغلقت عند المركز {center}")


def main():
    # المرحلة 1 (ص370–380): زهرة 12 بتلة بالطول الثابت الأصلي 180 قبل إضافة المعامل
    print("=== المرحلة 1: زهرة 12 بتلة بطول جانب 180 ===")
    robot = Robot(x=0, y=0, heading=0)   # مركز قماش الفن Art Canvas
    draw_flower(robot, 180)
    robot.summary()

    # المرحلة 2 (ص381–386): بعد إضافة المعامل — زهرتان متداخلتان في المركز نفسه
    print("\n=== المرحلة 2: زهرتان متداخلتان بقيمتي 100 و270 ===")
    robot = Robot(x=0, y=0, heading=0)
    draw_flower(robot, 100)           # زهرة صغيرة بقيمة إدخال 100
    draw_flower(robot, 270)           # زهرة كبيرة متداخلة معها بقيمة إدخال 270
    robot.summary()
    assert len(robot.segments) == 2 * 12 * 6  # زهرتان × 12 بتلة × 6 أضلاع

    # المرحلة 3 (ص387): زهرتان مختلفتا الحجم في مكانين مختلفين بقيمتي 100 و200
    print("\n=== المرحلة 3: زهرتان في مكانين مختلفين بقيمتي 100 و200 ===")
    robot = Robot(x=0, y=0, heading=0)
    robot.pen_up()                    # لبنة: قل القلم لأعلى أثناء الانتقال حتى لا يرسم خطًا زائدًا
    robot.turn_for(90, "right")       # لبنة: انعطف يمينًا 90 درجة
    robot.drive_for(650)              # لبنة: تحرك إلى الأمام 650 مم لموضع الزهرة الصغيرة
    draw_flower(robot, 100)           # الزهرة الصغيرة بقيمة إدخال 100
    robot.pen_up()                    # لبنة: قل القلم لأعلى قبل الانتقال الثاني
    robot.drive_for(1000, "backward")  # لبنة: تحرك إلى الخلف 1000 مم لموضع الزهرة الكبيرة
    draw_flower(robot, 200)           # الزهرة الكبيرة بقيمة إدخال 200
    robot.summary()
    assert robot.position() == (-350.0, 0.0), robot.position()
    print("✓ تحقق: الزهرات الأربع (180، و100+270 متداخلتان، و100 و200 منفصلتان) انغلقت كلها عند مراكزها، والعنصر نفسه لم يتغير — تغيّرت قيمة المعامل فقط")


if __name__ == "__main__":
    main()
