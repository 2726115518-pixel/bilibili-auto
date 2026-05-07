from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import pyautogui
import time
import random

options = webdriver.EdgeOptions()
options.add_argument(r'--user-data-dir=C:\Users\27261\Desktop\code5\edge_profile')

service = Service(r'C:\Users\27261\Desktop\code5\msedgedriver.exe')
driver = webdriver.Edge(service=service, options=options)
driver.maximize_window()

driver.get('https://www.bilibili.com')
time.sleep(3)

videos = driver.find_elements(By.CSS_SELECTOR, 'a[href*="/video/BV"]')
random_video = random.choice(videos)
url = random_video.get_attribute('href')
print("打开视频：", url)

driver.get(url)
time.sleep(4)

# 直接用固定坐标点赞
pyautogui.click(190, 1444)
print("点赞成功！")

input("按回车键关闭...")