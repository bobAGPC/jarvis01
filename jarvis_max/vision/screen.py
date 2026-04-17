
import pyautogui

def analyze_screen():
    img = pyautogui.screenshot()
    img.save("screen.png")
    return "capturado"
