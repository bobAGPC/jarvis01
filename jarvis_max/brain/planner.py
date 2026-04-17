
from openai import OpenAI
import json

client = OpenAI(api_key="SUA_API_KEY")

def plan(goal, memory):
    prompt=f'''
Você é um agente JARVIS.
Crie plano JSON seguro.

Objetivo:{goal}
Memória:{memory}

Formato:
{{
 "steps":[
  {{"action":"open_app","app":"notepad"}},
  {{"action":"open_site","url":"https://google.com"}},
  {{"action":"wait","time":2}}
 ]
}}
'''
    r=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )
    try:
        return json.loads(r.choices[0].message.content)
    except:
        return {"steps":[]}
