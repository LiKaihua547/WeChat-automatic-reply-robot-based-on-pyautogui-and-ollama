import pyautogui
import pyperclip
import time
import ai_model
pyautogui.PAUSE = 0.5
new_msg_icon = "redhot.png"
latest_msg_x = 915
latest_msg_y = 740
input_box_x = 876
input_box_y = 839
robot_msg = "你好，我是华子"

try:
    while True:
        try:
            new_msg_pos = pyautogui.locateCenterOnScreen(new_msg_icon, confidence=0.8)
            if new_msg_pos:
                pyautogui.click(new_msg_pos)
                pyautogui.moveTo(latest_msg_x, latest_msg_y)
                pyautogui.doubleClick(latest_msg_x, latest_msg_y)
                pyautogui.hotkey("ctrl", "c")
                input_content = pyperclip.paste()
                if input_content!=None:
                    response_content = ai_model.chat_with_ai(input_content)
                    pyperclip.copy(response_content)
                    pyautogui.click(input_box_x, input_box_y)
                    pyautogui.hotkey("ctrl", "v")
                    pyautogui.press("enter")
                    time.sleep(1)
        except:
            time.sleep(1)
except KeyboardInterrupt:
    print("程序结束")