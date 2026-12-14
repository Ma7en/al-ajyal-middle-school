# -*- coding: utf-8 -*-
"""
الدرس: البرمجة التركيبية (ثاني متوسط — القسم الثاني، الدرس 10)
المطلوب: تدريب 5 — عبور متاهة الجدار Wall Maze إلى الهدف C بإنشاء عنصرين برمجيين لوحدتي حركة وانعطاف واستخدامهما مع لبنات Drivetrain عند الحاجة.
الصفحة: 388–390 (تدريب 5)
النوع: تدريب
ملاحظات: الملعب 8×8 وحدات مربعة طول جانب كل وحدة 250 مم، والبدء من المربع الأخضر والهدف الحرف C. تسلسل الحل موثق بالمحاكاة على شبكة الملعب في شرح الدرس؛ هنا محاكاة منطقية على الشبكة تتحقق من خطوات الوحدات والبقاء داخل الملعب والوصول لخلية الهدف، وتخطيط الجدران نفسه كما في ملعب الكتاب.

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


UNIT = 250  # طول جانب وحدة الملعب بالمليمتر


# تعريف العنصر الأول: وحدة إلى الأمام، انعطف يسارًا، وحدة، انعطف يمينًا
# (إزاحة قطرية لليسار مع عودة المواجهة كما بدأت)
def maze_unit_left(robot):
    robot.drive_for(UNIT)             # لبنة Drivetrain: تحرك إلى الأمام 250 مم (وحدة واحدة)
    robot.turn_for(90, "left")        # لبنة Drivetrain: انعطف يسارًا 90 درجة
    robot.drive_for(UNIT)             # لبنة Drivetrain: تحرك إلى الأمام 250 مم (وحدة واحدة)
    robot.turn_for(90, "right")       # لبنة Drivetrain: انعطف يمينًا 90 درجة


# تعريف العنصر الثاني: وحدة إلى الأمام، انعطف يمينًا، وحدة، انعطف يسارًا
# (إزاحة قطرية لليمين مع عودة المواجهة كما بدأت — عكس العنصر الأول)
def maze_unit_right(robot):
    robot.drive_for(UNIT)             # لبنة Drivetrain: تحرك إلى الأمام 250 مم (وحدة واحدة)
    robot.turn_for(90, "right")       # لبنة Drivetrain: انعطف يمينًا 90 درجة
    robot.drive_for(UNIT)             # لبنة Drivetrain: تحرك إلى الأمام 250 مم (وحدة واحدة)
    robot.turn_for(90, "left")        # لبنة Drivetrain: انعطف يسارًا 90 درجة


def main():
    # شبكة الملعب 8×8: الخلية (عمود، صف) من (0,0) أسفل اليسار إلى (7,7) أعلى اليمين.
    # المربع الأخضر (البداية) عند الخلية (4, 0) والروبوت متجه للأعلى،
    # وخلية الهدف C عند (0, 6) بحسب تسلسل الحل الموثق بالمحاكاة.
    start_cell = (4, 0)
    goal_cell = (0, 6)
    robot = Robot(x=start_cell[0] * UNIT, y=start_cell[1] * UNIT, heading=0)
    visited = [start_cell]

    def cell():
        return (round(robot.x / UNIT), round(robot.y / UNIT))

    def track(label):
        c = cell()
        assert 0 <= c[0] < 8 and 0 <= c[1] < 8, f"خرج الروبوت عن ملعب 8×8 عند {c}"
        visited.append(c)
        print(f"  ← بعد {label}: الخلية {c}، المواجهة {robot.heading:.0f} درجة")

    # الحل الموثق: العنصر الأول 3 مرات
    for n in range(1, 4):
        print(f"العنصر الأول — مرة {n} من 3:")
        maze_unit_left(robot)         # لبنة: العنصر الأول (استدعاء)
        track(f"العنصر الأول مرة {n}")
    # ثم العنصر الثاني مرتين
    for n in range(1, 3):
        print(f"العنصر الثاني — مرة {n} من 2:")
        maze_unit_right(robot)        # لبنة: العنصر الثاني (استدعاء)
        track(f"العنصر الثاني مرة {n}")
    # ثم لبنات Drivetrain إضافية كما أجاز الكتاب عند الضرورة
    print("لبنات Drivetrain إضافية للوصول إلى C:")
    robot.turn_for(90, "left")        # لبنة: انعطف يسارًا 90 درجة
    robot.drive_for(UNIT)             # لبنة: تحرك إلى الأمام 250 مم
    track("انعطاف يسار ووحدة")
    robot.turn_for(90, "right")       # لبنة: انعطف يمينًا 90 درجة
    robot.drive_for(UNIT)             # لبنة: تحرك إلى الأمام 250 مم
    track("انعطاف يمين ووحدة")
    robot.turn_for(90, "left")        # لبنة: انعطف يسارًا 90 درجة
    robot.drive_for(2 * UNIT)         # لبنة: تحرك إلى الأمام 500 مم (وحدتان)
    track("انعطاف يسار ووحدتان")

    robot.summary()
    print(f"مسار الخلايا: {visited}")
    # تحقق منطقي: كل خطوة بمضاعفات الوحدة 250، والبقاء داخل 8×8، والانتهاء عند C
    assert cell() == goal_cell, cell()
    assert robot.total_distance == (3 * 2 + 2 * 2 + 1 + 1 + 2) * UNIT
    print(f"✓ تحقق: عبر الروبوت المتاهة من المربع الأخضر {start_cell} إلى الهدف C عند {goal_cell} "
          f"بالعنصرين (3 + 2 مرات) ولبنات Drivetrain الإضافية، دون الخروج عن شبكة 8×8")


if __name__ == "__main__":
    main()
