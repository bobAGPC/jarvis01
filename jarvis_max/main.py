
from core.jarvis import Jarvis

j = Jarvis()

while True:
    cmd = j.listen()
    if cmd:
        j.run(cmd)
