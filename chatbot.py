from openai import OpenAI
from config import OPENAI_API_KEY
from prompts import system_prompt

client = OpenAI(api_key=OPENAI_API_KEY, base_url="https://openrouter.ai/api/v1")

class Chatbot():
    def __init__(self):
        self.history = [{"role": "system", "content": system_prompt()}]

    def ask(self, user_input):
        self.history.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=self.history)

        reply = response.choices[0].message.content

        self.history.append({"role": "assistant", "content": reply})
        
        return reply