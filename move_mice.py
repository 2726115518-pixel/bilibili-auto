import pyautogui
import time

time.sleep(3)

location = pyautogui.locateOnScreen(
    r'C:\Users\27261\Desktop\code5\like.png',
    confidence=0.8
)

if location:
    print("找到了！", location)
    pyautogui.click(location)
else:
    print("没找到")