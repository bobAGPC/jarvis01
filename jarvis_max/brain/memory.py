
import json, os

FILE="memory.json"

class Memory:
    def load(self):
        if not os.path.exists(FILE):
            return []
        return json.load(open(FILE))

    def save(self,d):
        m=self.load()
        m.append(d)
        json.dump(m,open(FILE,"w"),indent=2)
