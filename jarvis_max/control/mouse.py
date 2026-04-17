
import pyautogui

def smart_click():
    w,h = pyautogui.size()
    pyautogui.moveTo(w//2, h//2)
    pyautogui.click()
