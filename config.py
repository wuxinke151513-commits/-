# config.py
MONGODB_URI = "mongodb://admin:123456@localhost:27017/haodf_db?authSource=admin"
DB_NAME = "haodf_db"
COLLECTION_NAME = "doctors"

# 采集设置
MAX_DOCTORS_PER_RUN = 20          # 每轮采集上限（测试用）
HEADLESS = False                  # 先设 False，可见浏览器调试；成功后再改 True
USE_STEALTH = True                # 启用 stealth 伪装
PROXY = None                      # 格式 "http://user:pass@ip:port" 或 None

# 起始列表页（2026年3月当前有效入口，根据实际情况微调）
START_LIST_URLS = [
    "https://www.haodf.com/doctor/list-all-neike.html",       # 内科示例
    "https://www.haodf.com/doctor/list-all-erkezonghe.html",  # 儿科示例
    # 加更多城市/科室
]

