# الدرس: المكتبات البرمجية (ثالث متوسط - القسم الأول)
# المطلوب: عرض صورتين بـ pygame (خلفية stars.png وصورة Earth.png) على نافذة 1200×800
# صفحة الكتاب: 167–168 | النوع: مثال
# يحتاج الكتاب صورتين في مجلد البرنامج نفسه؛ ولأنهما غير متوفرتين هنا،
# يولّد البرنامج صورتين نموذجيتين برمجيًا عند غيابهما حتى يعمل فورًا،
# ويمكنك استبدالهما بصورتيك بالاسمين نفسيهما متى توفرتا.
# تصحيح على الكتاب (ص168): convert_alpha لا يزيل الخلفية البيضاء؛
# هو يحفظ قناة الشفافية إن وجدت أصلًا في الصورة.
# شغّل الملف لتظهر النافذة عشر ثوانٍ ثم تُغلق.

import os
import random
import time
import pygame

# مجلد هذا البرنامج نفسه، حيث يجب أن تكون الصورتان
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STARS_PATH = os.path.join(BASE_DIR, "stars.png")
EARTH_PATH = os.path.join(BASE_DIR, "Earth.png")

pygame.init()                              # تهيئة جميع دوال pygame
window = pygame.display.set_mode((1200, 800))  # فتح نافذة بعرض 1200 وارتفاع 800

# توليد صورتين نموذجيتين عند غياب صورتي الكتاب
if not os.path.exists(STARS_PATH):
    stars = pygame.Surface((1200, 800))
    stars.fill((5, 5, 40))                 # سماء ليلية داكنة
    random.seed(22)
    for _ in range(400):                   # نجوم متناثرة
        x = random.randint(0, 1199)
        y = random.randint(0, 799)
        r = random.choice((1, 1, 2, 3))
        pygame.draw.circle(stars, (255, 255, 255), (x, y), r)
    pygame.image.save(stars, STARS_PATH)

if not os.path.exists(EARTH_PATH):
    earth = pygame.Surface((400, 400), pygame.SRCALPHA)  # خلفية شفافة
    pygame.draw.circle(earth, (40, 110, 220), (200, 200), 190)   # محيطات الأرض
    for cx, cy, r in [(140, 150, 70), (260, 240, 80), (180, 300, 55), (300, 130, 45)]:
        pygame.draw.circle(earth, (60, 170, 80), (cx, cy), r)    # قارات نموذجية
    pygame.draw.circle(earth, (255, 255, 255), (200, 45), 35)    # غطاء قطبي
    pygame.image.save(earth, EARTH_PATH)

# تحميل الصورتين كما في الكتاب
background = pygame.image.load(STARS_PATH).convert()
image = pygame.image.load(EARTH_PATH).convert_alpha()

window.blit(background, (0, 0))            # الخلفية عند النقطة (0,0) لتملأ النافذة
window.blit(image, (300, 200))             # صورة الأرض عند النقطة (300,200)

pygame.display.update()                    # عرض الصور على الشاشة
time.sleep(10)                             # إبقاء النافذة ظاهرة عشر ثوانٍ
pygame.quit()                              # إغلاق pygame
