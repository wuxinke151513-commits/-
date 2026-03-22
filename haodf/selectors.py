# haodf/selectors.py

# 医生列表页
DOCTOR_CARD = "div.doctor-card, li.doctor-item, div.hp-doctor-card"  # 2026年常见类名
NAME = ".doctor-name a, h4 a, .name"
TITLE = ".doctor-title, .prof, .title"
HOSPITAL = ".hospital-name, .hp-name"
DETAIL_LINK = "a[href*='/doctor/']"  # 相对链接

# 详情页
PATIENT_COUNT = ".serve-num, [data-testid='serve-num'], .patients-count"
GOOD_RATE = ".good-rate, .satisfaction"
PRICE_SECTION = ".service-price, .price-item"
TEXT_PRICE = "text('图文') + span.price, .text-price"
PHONE_PRICE = "text('电话') + span.price"
VIDEO_PRICE = "text('视频') + span.price"

EVALUATION = ".evaluation-item, .comment"