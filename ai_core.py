import os
import openai
from dotenv import load_dotenv
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY", "")

def call_chat(system, user, model="gpt-4o-mini", temperature=0.35, max_tokens=400):
    try:
        resp = openai.ChatCompletion.create(
            model=model,
            messages=[{"role":"system","content":system},{"role":"user","content":user}],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"[OpenAI error: {e}]"

def simplify_text(text):
    system = "You are an empathetic reading assistant. Simplify text for a 10-14 year old."
    user = f"Simplify and summarize:\n\n{text}"
    return call_chat(system, user, temperature=0.25)

def break_task(task):
    system = "You are a calm productivity coach. Break tasks into 5 small, timeboxed steps with an immediate starter action."
    user = f"Task: {task}"
    return call_chat(system, user, temperature=0.45)

def describe_image_text(ocr_text=''):
    system = "You are an objective visual narrator for blind users. Describe the main scene and visible text if any."
    user = f"OCR text: {ocr_text}"
    return call_chat(system, user, temperature=0.35)
