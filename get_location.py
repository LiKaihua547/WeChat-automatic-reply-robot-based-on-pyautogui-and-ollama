import pyautogui
import time
print("移动鼠标到目标位置，按Ctrl+C结束，将打印坐标")
try:
    while True:
        x, y = pyautogui.position()  # 获取鼠标当前坐标
        print(f"当前坐标：x={x}, y={y}")
        time.sleep(0.2)
except KeyboardInterrupt:
    print("坐标获取完成！")