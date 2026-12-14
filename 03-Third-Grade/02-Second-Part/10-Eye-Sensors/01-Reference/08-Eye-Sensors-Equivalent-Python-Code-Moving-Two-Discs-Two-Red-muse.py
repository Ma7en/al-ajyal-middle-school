# -*- coding: utf-8 -*-
"""
الدرس: مستشعرات العين (ثالث متوسط — القسم الثاني، الدرس 10)
المطلوب: مثال 5: نقل قرصين معدنيين أحمرين في Disk Transport إلى المربع الأحمر بثلاثة عناصر (To the walled area، Navigate in the walled area، Return to red square) تتكرر مرتين مع الالتقاط والإسقاط بالمغناطيس
الصفحة: 394–405
النوع: مثال
ملاحظات: أرقام المثال (سرعة 20%، مسافة 400، رجوع 30، X أكبر من 0، Y أقل من -900) معايرة لملعب Disk Transport ومواضع بدايته؛ المحاكاة تبني ملعبًا مكافئًا يحقق الشروط نفسها.

هذا الملف بديل بايثون مكافئ للبنات VEXcode VR: يعمل فعليًا دون المنصة بمحاكاة
كاملة للروبوت وملعبه (موضع X/Y بالمليمتر، مواجهة، جدران وعوائق ومناطق أرضية
وأقراص، مستشعرات مسافة وعينين ومصدّي اصطدام، مغناطيس وقلم) تطبع تتبع الحركة
وقراءات المستشعرات، والتعليقات العربية تشرح كل لبنة مكافئة. حلقات Forever
والانتظار محاكاة بعدد محدود من الخطوات حتى ينتهي التشغيل ويتحقق ذاتيًا.
"""

import math


class Robot:
    """محاكاة كاملة لروبوت VEXcode VR دون الحاجة إلى المنصة.

    الإحداثيات بالمليمتر: X يمينًا وY لأعلى. زاوية المواجهة: 0 = شمالًا،
    وتزيد مع الانعطاف يمينًا (90 شرقًا، 180 جنوبًا، 270 غربًا).
    العالم: جدران (مقاطع مستقيمة)، عوائق دائرية واقفة، مناطق أرضية ملوّنة،
    وأقراص معدنية على الأرضية يلتقطها المغناطيس الكهربائي.
    المستشعرات: مسافة أمامية بالليزر، عين أمامية (قريب/لون ضمن 65 مم كما
    في صورة الكتاب)، عين سفلية (لون الأرضية/القرص تحت الروبوت)، ومصدّا
    اصطدام أيسر/أيمن لا يُضغطان إلا عند اللمس الفعلي.
    """

    EYE_RANGE = 65      # مسافة اكتشاف العين الأمامية في الكتاب (مم)
    NO_OBJECT = 3500    # قراءة «المسار خالٍ»: أكبر من 3000 مم

    def __init__(self, x=0, y=0, heading=0, walls=None, obstacles=None,
                 floor_zones=None, disks=None):
        self.x, self.y = float(x), float(y)
        self.heading = float(heading) % 360
        self.drive_velocity = 50
        self.turn_velocity = 50
        self.pen_is_down = False
        self.pen_color = "أسود"
        self.segments = []
        self.total_distance = 0.0
        self.walls = walls or []            # {x1,y1,x2,y2,color,name}
        self.obstacles = obstacles or []    # {x,y,r,color,name} عوائق واقفة
        self.floor_zones = floor_zones or []  # {shape,color,...} مناطق أرضية
        self.disks = disks or []            # {x,y,r,color,name,carried}
        self.carrying = None
        self._open_motion = ("drive", "forward")
        print(f"البداية: X={self._fmt(self.x)} ، Y={self._fmt(self.y)} ، "
              f"المواجهة={self._fmt(self.heading)} درجة")

    @staticmethod
    def _fmt(v):
        v = round(float(v), 1)
        return f"{0.0 if v == 0 else v:.1f}"

    def position(self):
        return (round(self.x, 6) + 0.0, round(self.y, 6) + 0.0)

    # ---------- مستشعر المسافة الأمامية FrontDistance ----------
    def _ray_hit(self, heading=None):
        """أقرب إصابة لشعاع الليزر: (المسافة، اللون، الاسم) أو None."""
        h = self.heading if heading is None else heading
        rad = math.radians(h)
        dx, dy = math.sin(rad), math.cos(rad)
        best = None
        for w in self.walls:
            ex, ey = w["x2"] - w["x1"], w["y2"] - w["y1"]
            den = dx * ey - dy * ex
            if abs(den) < 1e-9:
                continue
            t = ((w["x1"] - self.x) * ey - (w["y1"] - self.y) * ex) / den
            u = ((w["x1"] - self.x) * dy - (w["y1"] - self.y) * dx) / den
            if t >= 0 and 0 <= u <= 1 and (best is None or t < best[0]):
                best = (t, w.get("color"), w.get("name", "جدار"))
        for o in self.obstacles:
            ox, oy = o["x"] - self.x, o["y"] - self.y
            proj = ox * dx + oy * dy
            if proj < 0:
                continue
            perp2 = ox * ox + oy * oy - proj * proj
            if perp2 > o["r"] ** 2:
                continue
            t = proj - math.sqrt(o["r"] ** 2 - perp2)
            if t >= 0 and (best is None or t < best[0]):
                best = (t, o.get("color"), o.get("name", "عائق"))
        return best

    def front_distance_mm(self):
        """لبنة مُراسل رقمية: FrontDistance in mm — المسافة لأقرب كائن.
        أكبر من 3000 تعني أن المسار خالٍ أمام الروبوت."""
        hit = self._ray_hit()
        if hit is None or hit[0] > 3000:
            return float(self.NO_OBJECT)
        return hit[0]

    def front_found_object(self):
        """لبنة مُراسل منطقية: FrontDistance found an object?
        صواب عند وجود كائن في المجال ولو بعيدًا — لا تعني أنه قريب."""
        return self.front_distance_mm() <= 3000

    # ---------- مستشعرا العين FrontEye / DownEye ----------
    def front_eye_near(self):
        """لبنة: FrontEye is near object? — كائن قريب أمام الروبوت."""
        hit = self._ray_hit()
        return hit is not None and hit[0] <= self.EYE_RANGE

    def front_eye_detects(self, color):
        """لبنة: FrontEye detects (color)? — ترجع صواب/خطأ عن لون محدد."""
        hit = self._ray_hit()
        return hit is not None and hit[0] <= self.EYE_RANGE and hit[1] == color

    def front_eye_color(self):
        hit = self._ray_hit()
        if hit is not None and hit[0] <= self.EYE_RANGE:
            return hit[1]
        return None  # «لا شيء»: غياب الألوان الثلاثة، وليس لونًا رابعًا

    def _disk_under(self):
        for d in self.disks:
            if not d.get("carried") and math.hypot(d["x"] - self.x, d["y"] - self.y) <= d["r"]:
                return d
        return None

    def down_eye_near(self):
        """لبنة: DownEye is near object? — قرص/كائن تحت الروبوت."""
        return self._disk_under() is not None

    def down_eye_color(self):
        d = self._disk_under()
        if d is not None:
            return d["color"]
        for z in self.floor_zones:
            if z["shape"] == "rect" and z["x_min"] <= self.x <= z["x_max"] \
                    and z["y_min"] <= self.y <= z["y_max"]:
                return z["color"]
            if z["shape"] == "circle" and math.hypot(z["x"] - self.x, z["y"] - self.y) <= z["r"]:
                return z["color"]
        return None

    def down_eye_detects(self, color):
        """لبنة: DownEye detects (color)? — لون الأرضية تحت الروبوت."""
        return self.down_eye_color() == color

    # ---------- مستشعرا الاصطدام BumperLeft / BumperRight ----------
    def bumper_pressed(self, side):
        """لبنة: Bumper pressed? — صواب فقط عندما يُضغط المصد بلمس جدار
        أو كائن. تصحيح على الكتاب: الاكتشاف عند اللمس نفسه لا قبله؛
        التجنب قبل اللمس مهمة مستشعري المسافة والعين."""
        rad = math.radians(self.heading)
        px, py = math.cos(rad), -math.sin(rad)  # اتجاه اليمين
        off = 40 if side == "right" else -40
        bx, by = self.x + off * px, self.y + off * py
        for w in self.walls:
            ex, ey = w["x2"] - w["x1"], w["y2"] - w["y1"]
            L2 = ex * ex + ey * ey
            u = 0 if L2 == 0 else max(0, min(1, ((bx - w["x1"]) * ex + (by - w["y1"]) * ey) / L2))
            if math.hypot(bx - (w["x1"] + u * ex), by - (w["y1"] + u * ey)) <= 5:
                return True
        for o in self.obstacles:
            if math.hypot(bx - o["x"], by - o["y"]) <= o["r"] + 5:
                return True
        return False

    # ---------- لبنات الحركة ----------
    def set_drive_velocity(self, percent):
        """لبنة: اضبط سرعة القيادة إلى (٪)."""
        self.drive_velocity = percent
        print(f"اضبط سرعة القيادة إلى {percent if isinstance(percent,int) else round(percent,1)}%")

    def _move(self, signed_mm):
        start = (self.x, self.y)
        rad = math.radians(self.heading)
        self.x += signed_mm * math.sin(rad)
        self.y += signed_mm * math.cos(rad)
        self.total_distance += abs(signed_mm)
        if self.pen_is_down and signed_mm:
            self.segments.append((self.pen_color, abs(signed_mm), start, (self.x, self.y)))
        if self.carrying is not None:
            self.carrying["x"], self.carrying["y"] = self.x, self.y

    def drive_for(self, distance_mm, direction="forward"):
        """لبنة: تحرك للأمام/للخلف (مسافة بالمليمتر)."""
        signed = distance_mm if direction == "forward" else -distance_mm
        start = (self.x, self.y)
        self._move(signed)
        label = "للأمام" if direction == "forward" else "للخلف"
        note = " [رسم بالقلم]" if self.pen_is_down else ""
        print(f"تحرك {label} {round(distance_mm,1)} مم بسرعة {round(float(self.drive_velocity),1)}%: "
              f"({self._fmt(start[0])}, {self._fmt(start[1])}) ← "
              f"({self._fmt(self.x)}, {self._fmt(self.y)}){note}")

    def turn_for(self, degrees, direction="right"):
        """لبنة: انعطف يمينًا/يسارًا (زاوية بالدرجات)."""
        self.heading = (self.heading + (degrees if direction == "right" else -degrees)) % 360
        label = "يمينًا" if direction == "right" else "يسارًا"
        print(f"انعطف {label} {degrees} درجة: المواجهة الآن {self._fmt(self.heading)} درجة")

    def drive_open(self, direction="forward"):
        """لبنة: تحرك (دون مسافة) — يستمر حتى توقفه لبنة أوقف القيادة."""
        self._open_motion = ("drive", direction)
        label = "للأمام" if direction == "forward" else "للخلف"
        print(f"تحرك {label} (حركة مفتوحة) بسرعة {round(float(self.drive_velocity),1)}%")

    def wait_until(self, condition, description, step=5.0):
        """لبنة: الانتظار حتى (شرط) — يفحص الشرط أثناء الحركة المفتوحة."""
        kind, direction = self._open_motion
        checks = 0
        while not condition(self):
            signed = step if direction == "forward" else -step
            self._move(signed)
            checks += 1
            if checks > 100000:
                raise RuntimeError("لم يتحقق شرط الانتظار — راجع الشرط والاتجاه")
        print(f"الانتظار حتى ({description}): تحقق بعد {checks} خطوة فحص، "
              f"الموضع ({self._fmt(self.x)}, {self._fmt(self.y)})")
        return checks

    def stop_driving(self):
        """لبنة: أوقف القيادة."""
        print(f"أوقف القيادة عند ({self._fmt(self.x)}, {self._fmt(self.y)})")

    def wait_seconds(self, seconds):
        """لبنة: الانتظار (ثوانٍ) — في المحاكاة نطبعها دون تأخير فعلي."""
        print(f"الانتظار {seconds} ثانية")

    # ---------- المغناطيس الكهربائي والقلم والطباعة ----------
    def energize_magnet(self, action):
        """لبنة: energize magnet to boost/drop — التقاط قرص معدني أو إسقاطه."""
        if action == "boost":
            near = [d for d in self.disks if not d.get("carried")
                    and math.hypot(d["x"] - self.x, d["y"] - self.y) <= 80]
            assert near, "لا قرص معدني تحت المغناطيس للالتقاط"
            self.carrying = near[0]
            self.carrying["carried"] = True
            self.carrying["x"], self.carrying["y"] = self.x, self.y
            print(f"فعّل المغناطيس للالتقاط boost: التقط «{self.carrying['name']}»")
        else:
            assert self.carrying is not None, "لا قرص محمول لإسقاطه"
            self.carrying["carried"] = False
            self.carrying["x"], self.carrying["y"] = self.x, self.y
            print(f"فعّل المغناطيس للإسقاط drop: أسقط «{self.carrying['name']}» "
                  f"عند ({self._fmt(self.x)}, {self._fmt(self.y)})")
            self.carrying = None

    def pen_down(self):
        """لبنة: نقل القلم أسفل — يبدأ رسم خط المسار."""
        self.pen_is_down = True
        print(f"نقل القلم أسفل (اللون: {self.pen_color}) — يبدأ الرسم")

    def pen_up(self):
        """لبنة: نقل القلم فوق — يتوقف الرسم."""
        self.pen_is_down = False
        print("نقل القلم فوق — يتوقف الرسم")

    def print_block(self, message):
        """لبنة: اطبع في وحدة تحكم العرض Print Console."""
        print(f"[وحدة تحكم العرض] {message}")

    def summary(self):
        print("-" * 60)
        print(f"الموضع النهائي: X={self._fmt(self.x)} ، Y={self._fmt(self.y)}")
        print(f"زاوية المواجهة: {self._fmt(self.heading)} درجة")
        print(f"المسافة الكلية المقطوعة: {self._fmt(self.total_distance)} مم")
        if self.segments:
            total = sum(s[1] for s in self.segments)
            print(f"مقاطع رسم القلم: {len(self.segments)} مقطعًا بمجموع {self._fmt(total)} مم")


def monitor(name, value):
    """محاكاة وحدة مراقبة التحكم Monitor Console: عرض قيمة حالية."""
    print(f"[مراقبة التحكم] {name} = {value}")


def wall(x1, y1, x2, y2, color=None, name="جدار"):
    return {"x1": x1, "y1": y1, "x2": x2, "y2": y2, "color": color, "name": name}


BACK30 = []


def to_the_walled_area(robot):
    """عنصر: To the walled area — سرعة 20% حتى مسافة القلعة أقل من 400."""
    robot.set_drive_velocity(20)  # لبنة: اضبط سرعة القيادة إلى 20%
    robot.drive_open("forward")   # لبنة: تحرك إلى الأمام
    # لبنة: الانتظار حتى (المسافة الأمامية أقل من 400 مم)
    robot.wait_until(lambda r: r.front_distance_mm() < 400,
                     "FrontDistance in mm < 400", step=10)
    robot.turn_for(90, "left")    # لبنة: انعطف يسارًا 90 درجة


def navigate_in_the_walled_area(robot):
    """عنصر: Navigate in the walled area — بحث حتى العين السفلية تستشعر أحمر."""
    # لبنة: كرر حتى (DownEye detects red?)
    steps = 0
    robot.drive_open("forward")  # لبنة: تحرك إلى الأمام داخل التكرار
    while not robot.down_eye_detects("red"):
        # لبنة: إذا (FrontEye is near object?) ارجع 30 وانعطف يمينًا 90
        if robot.front_eye_near():
            robot.drive_for(30, "reverse")
            BACK30.append(30)
            robot.turn_for(90, "right")
        else:
            robot._move(10)
        steps += 1
        assert steps < 1000
    robot.stop_driving()  # لبنة: أوقف القيادة فوق القرص الأحمر


def return_to_red_square(robot):
    """عنصر: Return to red square — رجوع بشرطي الموضع X وY."""
    robot.turn_for(90, "left")     # لبنة: انعطف يسارًا 90 درجة
    robot.drive_open("reverse")    # لبنة: تحرك إلى الخلف
    # لبنة: الانتظار حتى (الموضع X أكبر من 0)
    robot.wait_until(lambda r: r.x > 0, "الموضع X أكبر من 0", step=10)
    robot.turn_for(90, "right")    # لبنة: انعطف يمينًا 90 درجة
    robot.drive_open("reverse")    # لبنة: تحرك إلى الخلف
    # لبنة: الانتظار حتى (الموضع Y أقل من -900 مم)
    robot.wait_until(lambda r: r.y < -900, "الموضع Y أقل من -900", step=10)
    robot.stop_driving()           # لبنة: أوقف القيادة في المربع الأحمر


def main():
    robot = Robot(0, -1000, 0,
                  walls=[wall(-600, -600, -600, 800, name="جدار المنطقة"),
                         wall(-600, 800, 200, 800, name="جدار المنطقة"),
                         wall(-100, 0, 200, 0, name="القلعة")],
                  floor_zones=[{"shape": "circle", "x": 5, "y": -910, "r": 120,
                                "color": "red"}],
                  disks=[{"x": -505, "y": 300, "r": 60, "color": "red",
                          "name": "قرص أحمر 1", "carried": False},
                         {"x": -505, "y": 600, "r": 60, "color": "red",
                          "name": "قرص أحمر 2", "carried": False}])
    # البرنامج الرئيس: تكرار الإجراء مرتين لنقل القرصين
    for trip in range(2):
        print(f"\n=== نقل القرص {trip + 1} ===")
        to_the_walled_area(robot)
        navigate_in_the_walled_area(robot)
        robot.energize_magnet("boost")   # التقاط بالمغناطيس
        return_to_red_square(robot)
        robot.energize_magnet("drop")    # إسقاط في المربع الأحمر
        assert robot.x > 0 and robot.y < -900
    robot.summary()
    import math
    for d in robot.disks:
        assert math.hypot(d["x"] - 5, d["y"] + 910) <= 120, d
        assert not d["carried"]
    assert BACK30 == [30, 30]
    print("✓ تحقق: نقل قرصين أحمرين بثلاثة عناصر مكررة مرتين إلى المربع الأحمر")


if __name__ == "__main__":
    main()
