# -*- coding: utf-8 -*-
"""
الدرس: البرمجة التركيبية (ثاني متوسط — القسم الثاني، الدرس 10)
المطلوب: مثال 1 المتسلسل في VEXcode VR — رسم خط متعرج ببناء خطوة واحدة ثم تجميعها في عنصر برمجة جديد My Block باسم one step zigzag وتعريفه واستخدامه داخل تكرار 9 مرات (ملعب Grid Map).
الصفحة: 364–369
النوع: مثال
ملاحظات: لبنات القلم في بداية الرئيس لأنها تؤثر على كل خطوة؛ الخطوة الواحدة: أمام 200، يمين 90، أمام 200، يسار 90، فتعود المواجهة كما بدأت وتصلح وحدة تتكرر على القطر.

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


# تعريف العنصر define one step zigzag: لبنات الخطوة الواحدة الأربع تحت لبنة التعريف.
# في VEXcode VR: فئة My Blocks ← Make a Block ← الاسم one step zigzag ← OK،
# ثم وضع اللبنات الأربع تحت define، واستدعاء العنصر من الفئة في الرئيس.
def one_step_zigzag(robot):
    robot.drive_for(200)              # لبنة: تحرك إلى الأمام 200 مم (الضلع الأول)
    robot.turn_for(90, "right")       # لبنة: انعطف يمينًا 90 درجة
    robot.drive_for(200)              # لبنة: تحرك إلى الأمام 200 مم (الضلع الثاني)
    robot.turn_for(90, "left")        # لبنة: انعطف يسارًا 90 درجة — تعود المواجهة كما بدأت


def main():
    # يبدأ الروبوت في Grid Map من الركن السفلي الأيسر متجهًا للأعلى
    robot = Robot(x=-900, y=-900, heading=0)

    # المقطع الرئيس when started: لبنات ضبط خصائص القلم في البداية
    robot.pen_down()                  # لبنة: قل القلم لأسفل
    robot.set_pen_width("متوسط")      # لبنة: اضبط عرض القلم على متوسط (set pen width to medium)
    robot.set_pen_color("أخضر")       # لبنة: اضبط القلم على اللون أخضر (set pen color to green)

    # لبنة: تكرار 9 مرات (repeat 9) من فئة التحكم، وداخلها استدعاء العنصر كلبنة واحدة
    for step in range(1, 10):
        print(f"خطوة {step} من 9:")
        one_step_zigzag(robot)        # لبنة: one step zigzag (استدعاء العنصر)

    robot.summary()
    # تحقق هندسي: كل خطوة إزاحة (200، 200) والمواجهة تعود للأعلى،
    # فتسع خطوات تنتهي على قطر الشبكة بإزاحة 1800×1800 مم كما في صورة الكتاب
    assert robot.position() == (900.0, 900.0), robot.position()
    assert robot.heading == 0
    assert len(robot.segments) == 18  # ضلعان مرسومان في كل خطوة × 9 خطوات
    print("✓ تحقق: 9 خطوات متعرجة انتهت على القطر عند (900, 900) بإزاحة 1800×1800 مم، والمواجهة كما بدأت")


if __name__ == "__main__":
    main()
