from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "dummy_key"))

memory = {}

class Message(BaseModel):
    subject: str
    text: str

def get_agent_response(subject: str, system_prompt: str, text: str = None) -> str:
    if subject not in memory:
        memory[subject] = {"history": [], "progress": 0}
    
    if text:
        memory[subject]["history"].append({"role": "user", "content": text})
    
    messages = [{"role": "system", "content": system_prompt}] + memory[subject]["history"]
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages
        )
        content = response.choices[0].message.content
        memory[subject]["history"].append({"role": "assistant", "content": content})
        return content
    except Exception as e:
        return f"Error: {str(e)}"

@app.post("/explain")
def explain(msg: Message):
    return {"response": get_agent_response(msg.subject, "You are an Explainer Agent. Simplify concepts clearly.", msg.text)}

@app.post("/quiz")
def quiz(msg: Message):
    return {"response": get_agent_response(msg.subject, "You are a Quiz Agent. Generate a relevant question based on our history.", msg.text)}

@app.post("/motivate")
def motivate(msg: Message):
    progress = memory.get(msg.subject, {}).get("progress", 0)
    prompt = f"You are a Motivation Agent. Provide quick encouragement. The user progress is {progress}."
    return {"response": get_agent_response(msg.subject, prompt, msg.text)}

@app.post("/progress")
def update_progress(msg: Message):
    if msg.subject not in memory:
        memory[msg.subject] = {"history": [], "progress": 0}
    memory[msg.subject]["progress"] += int(msg.text)
    return {"progress": memory[msg.subject]["progress"]}

@app.get("/memory/{subject}")
def get_memory(subject: str):
    return memory.get(subject, {"history": [], "progress": 0})