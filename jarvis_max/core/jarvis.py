
from brain.planner import plan
from brain.executor import execute
from brain.memory import Memory
from vision.screen import analyze_screen
from control.mouse import smart_click
from ui.hud import show_status
from voice.io import listen, speak

class Jarvis:
    def __init__(self):
        self.memory = Memory()

    def listen(self):
        return listen()

    def run(self, cmd):
        show_status("Pensando...")
        speak("Pensando")

        mem = self.memory.load()
        p = plan(cmd, mem)

        show_status("Executando plano")
        execute(p)

        screen = analyze_screen()

        if "clicar" in cmd:
            smart_click()

        self.memory.save({"cmd":cmd,"plan":p,"screen":screen})

        show_status("Finalizado")
        speak("Concluído")
