
import subprocess, webbrowser, time

def execute(plan):
    for s in plan.get("steps",[]):
        a=s.get("action")

        if a=="open_app":
            subprocess.Popen(s.get("app"))

        elif a=="close_app":
            subprocess.call(f"taskkill /f /im {s.get('app')}.exe",shell=True)

        elif a=="open_site":
            webbrowser.open(s.get("url"))

        elif a=="wait":
            time.sleep(s.get("time",1))
