from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import random

# 打开Chrome
driver = webdriver.Chrome()

# 打开B站
driver.get('https://www.bilibili.com')

# 等页面加载
time.sleep(3)

# 找到所有视频链接
videos = driver.find_elements(By.CSS_SELECTOR, 'a[href*="/video/"]')

# 随机选一个
random_video = random.choice(videos)
print("打开视频：", random_video.get_attribute('href'))

# 点击
random_video.click()