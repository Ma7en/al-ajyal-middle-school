# -*- coding: utf-8 -*-
"""
الدرس: الإحداثيات في البرمجة (أول متوسط — القسم الثاني، الدرس 11)
المطلوب: تدريب 3 في VEXcode VR — بناءً على مقطع الدائرتين (الحمراء بخطوة 50 والخضراء
         بخطوة 60)، إنشاء دائرة أصغر من الحمراء وأخرى أكبر من الخضراء.
الصفحة: 331 (تدريب 3)
النوع: تدريب
ملاحظات: الحل يبقي الانعطاف 10 درجات والتكرار 36 ويغيّر الخطوة فقط: أصغر بخطوة 40
         وأكبر بخطوة 70. الانتقال بينهما 171 مم = 3 × 57 (فرق الخطوتين 30، وكل زيادة
         10 في الخطوة تحتاج انتقالًا نحو 57 لتوحيد المركز كما في مقطع الكتاب).
         اللونان (أزرق للصغيرة وأسود للكبيرة) اختيار حر لتمييزهما عن دائرتي المثال.

هذا الملف بديل بايثون مكافئ للبنات VEXcode VR: يعمل فعليًا دون المنصة بمحاكاة بسيطة
للروبوت (موضع X/Y بالمليمتر، زاوية مواجهة، سرعات قيادة/انعطاف، قلم رسم بألوان)
تطبع تتبع الحركة والمواضع النهائية، والتعليقات تشرح كل لبنة مكافئة.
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
        self.heading = float(heading) % 360   # الاتجاه الفعلي في الساحة
        self._gyro_offset = float(heading)    # مرجع الجيروسكوب (يُصفَّر بلبنة ضبط المواجهة)
        self.drive_velocity = 50          # سرعة القيادة الافتراضية 50%
        self.turn_velocity = 50           # سرعة الانعطاف الافتراضية 50%
        self.pen_is_down = False          # القلم مرفوع في البداية
        self.pen_color = "أسود"           # اللون الافتراضي للقلم
        self.segments = []                # مقاطع الرسم: (اللون، الطول، من، إلى)
        self.total_distance = 0.0
        print(f"البداية: X={self._fmt(self.x)} ، Y={self._fmt(self.y)} ، "
              f"المواجهة={self._fmt(self.gyro_heading)} درجة")

    @staticmethod
    def _fmt(value):
        value = round(value, 1)
        return f"{0.0 if value == 0 else value:.1f}"

    @property
    def gyro_heading(self):
        """لبنة الاستشعار: اتجاه المواجهة لنظام القيادة بالدرجات."""
        return (self.heading - self._gyro_offset) % 360

    def position(self):
        # تقريب يزيل بقايا الحساب العشري (مثل 1e-14) دون أن يغيّر الموضع فعليًا
        return (round(self.x, 6) + 0.0, round(self.y, 6) + 0.0)

    # --- لبنات ضبط السرعة ---
    def set_drive_velocity(self, percent):
        """لبنة: اضبط سرعة القيادة إلى (٪)."""
        self.drive_velocity = percent
        print(f"اضبط سرعة القيادة إلى {percent}%")

    def set_turn_velocity(self, percent):
        """لبنة: اضبط سرعة الانعطاف إلى (٪)."""
        self.turn_velocity = percent
        print(f"اضبط سرعة الانعطاف إلى {percent}%")

    # --- لبنات الحركة بمسافة/زاوية محددة ---
    def drive_for(self, distance_mm, direction="forward"):
        """لبنة: تحرك للأمام/للخلف (مسافة بالمليمتر)."""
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
        """لبنة: انعطف يمينًا/يسارًا (زاوية بالدرجات)."""
        self.heading = (self.heading + (degrees if direction == "right" else -degrees)) % 360
        label = "يمينًا" if direction == "right" else "يسارًا"
        print(f"انعطف {label} {degrees} درجة بسرعة انعطاف {self.turn_velocity}%: "
              f"المواجهة الآن {self._fmt(self.gyro_heading)} درجة")

    # --- لبنات الحركة المفتوحة والانتظار حتى يتحقق شرط ---
    def drive_open(self, direction="forward"):
        """لبنة: تحرك (دون مسافة) — يستمر حتى توقفه لبنة أوقف القيادة."""
        self._open_motion = ("drive", direction)
        label = "للأمام" if direction == "forward" else "للخلف"
        print(f"تحرك {label} (حركة مفتوحة بلا مسافة محددة) بسرعة قيادة {self.drive_velocity}%")

    def turn_open(self, direction="right"):
        """لبنة: انعطف (دون زاوية) — يستمر حتى يتحقق شرط الانتظار."""
        self._open_motion = ("turn", direction)
        label = "يمينًا" if direction == "right" else "يسارًا"
        print(f"انعطف {label} (انعطاف مفتوح بلا زاوية محددة) بسرعة انعطاف {self.turn_velocity}%")

    def wait_until(self, condition, description):
        """لبنة: الانتظار حتى (شرط) — تراقب الشرط أثناء الحركة المفتوحة وتوقف التقدم عند تحققه.

        خطوة المحاكاة تتناسب مع السرعة المضبوطة (كلما زادت السرعة كبرت الخطوة بين فحصين)،
        وهو ما يفسّر تجاوز الهدف قليلًا عند السرعات العالية في المنصة الحقيقية.
        """
        kind, direction = self._open_motion
        checks = 0
        while not condition(self):
            checks += 1
            if kind == "drive":
                step = max(1.0, self.drive_velocity / 10)  # مم بين كل فحصين
                signed = step if direction == "forward" else -step
                rad = math.radians(self.heading)
                self.x += signed * math.sin(rad)
                self.y += signed * math.cos(rad)
                self.total_distance += step
            else:
                step = max(0.5, self.turn_velocity / 10)  # درجات بين كل فحصين
                self.heading = (self.heading + (step if direction == "right" else -step)) % 360
            if checks > 100000:
                raise RuntimeError("لم يتحقق شرط الانتظار — راجع الشرط والاتجاه")
        print(f"الانتظار حتى ({description}): تحقق الشرط بعد {checks} فحصًا، "
              f"الموضع ({self._fmt(self.x)}, {self._fmt(self.y)})، "
              f"المواجهة {self._fmt(self.gyro_heading)} درجة")

    def stop_driving(self):
        """لبنة: أوقف القيادة."""
        print(f"أوقف القيادة عند ({self._fmt(self.x)}, {self._fmt(self.y)})")

    def wait_seconds(self, seconds):
        """لبنة: الانتظار (ثوانٍ) — في المحاكاة نطبعها دون تأخير فعلي."""
        print(f"الانتظار {seconds} ثانية")

    def set_heading(self, degrees):
        """لبنة: اضبط زاوية المواجهة إلى (درجة) — تعيد ضبط مرجع الجيروسكوب ولا تدير الروبوت فعليًا."""
        self._gyro_offset = self.heading - degrees
        print(f"اضبط زاوية المواجهة إلى {degrees} درجة (إعادة ضبط مرجع الجيروسكوب؛ "
              f"الاتجاه الفعلي في الساحة لم يتغير)")

    # --- لبنات العرض والقلم ---
    def print_block(self, message):
        """لبنة: اطبع (رسالة) في وحدة تحكم العرض."""
        print(f"[وحدة تحكم العرض] {message}")

    def set_cursor_next_row(self):
        """لبنة: اضبط المؤشر إلى الصف التالي (الرسالة التالية في سطر جديد)."""
        print("[وحدة تحكم العرض] (المؤشر إلى الصف التالي)")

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
        print(f"زاوية المواجهة (الجيروسكوب): {self._fmt(self.gyro_heading)} درجة")
        print(f"المسافة الكلية المقطوعة: {self._fmt(self.total_distance)} مم")
        if self.segments:
            by_color = {}
            for color, length, _a, _b in self.segments:
                by_color[color] = by_color.get(color, 0) + length
            details = "، ".join(f"{c}: {self._fmt(v)} مم" for c, v in by_color.items())
            print(f"مقاطع الرسم بالقلم: {len(self.segments)} مقطعًا ({details})")


def main():
    # موضع الروبوت الابتدائي في ساحة الفن قماش عند المركز (0, 0) متجهًا للأعلى
    robot = Robot(x=0, y=0, heading=0)

    # الدائرة الأصغر من الحمراء: خطوة 40 مم (بدل 50) وانعطاف 10 درجات، تكرار 36
    robot.set_pen_color("أزرق")     # لبنة: اضبط القلم على اللون الأزرق
    robot.pen_down()                # لبنة: نقل القلم أسفل
    start_small = robot.position()
    for _ in range(36):             # لبنة: تكرار 36
        robot.drive_for(40)         # لبنة: تحرك للأمام 40 مم
        robot.turn_for(10, "right")  # لبنة: انعطف يمينًا 10 درجات
    assert abs(robot.x - start_small[0]) < 0.01 and abs(robot.y - start_small[1]) < 0.01
    print("اكتملت الدائرة الصغيرة (خطوة 40) وعاد الروبوت إلى نقطة بدئها")

    # الانتقال دون رسم لتوحيد المركز: فرق الخطوتين 30 ← 3 × 57 = 171 مم
    robot.pen_up()                  # لبنة: نقل القلم فوق
    robot.turn_for(90, "left")      # لبنة: انعطف يسارًا 90 درجة
    robot.drive_for(171)            # لبنة: تحرك للأمام 171 مم
    robot.turn_for(90, "right")     # لبنة: انعطف يمينًا 90 درجة (يعود متجهًا للأعلى)

    # الدائرة الأكبر من الخضراء: خطوة 70 مم (بدل 60) وانعطاف 10 درجات، تكرار 36
    robot.set_pen_color("أسود")     # لبنة: اضبط القلم على اللون الأسود
    robot.pen_down()                # لبنة: نقل القلم أسفل
    start_big = robot.position()
    for _ in range(36):             # لبنة: تكرار 36
        robot.drive_for(70)         # لبنة: تحرك للأمام 70 مم
        robot.turn_for(10, "right")  # لبنة: انعطف يمينًا 10 درجات
    robot.pen_up()                  # لبنة: نقل القلم فوق في نهاية المقطع
    assert abs(robot.x - start_big[0]) < 0.01 and abs(robot.y - start_big[1]) < 0.01
    print("اكتملت الدائرة الكبيرة (خطوة 70) وعاد الروبوت إلى نقطة بدئها")

    robot.summary()
    assert robot.gyro_heading == 0
    print("✓ تحقق: دائرة بخطوة 40 أصغر من الحمراء (50)، ودائرة بخطوة 70 أكبر من الخضراء (60)")


if __name__ == "__main__":
    main()
