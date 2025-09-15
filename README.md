# ♿ Disability-AI
**Universal Accessibility AI Companion**  
_A revolutionary project to empower people with disabilities using AI + assistive technologies._

---

## 🌍 Problem Statement
Millions of people with disabilities (visual, hearing, motor, cognitive) face barriers in education, employment, and daily life. Existing tools are often **siloed** (only for one disability) and **not affordable**.

---

## 💡 Our Solution
Disability-AI is a **single platform** that provides:
- 🗣️ **Speech-to-Text & Text-to-Speech** (for hearing & speech disabilities)  
- 👁️ **AI-powered Visual Narration** (for blindness, using Whisper + DALL·E)  
- 📝 **Dyslexia-friendly reading mode** (AI rephrases content to simple text)  
- ⚡ **Smart daily assistant** (reminders, task simplification, summaries)  
- 🎯 **Adaptive interface** — one app, multiple accessibility modes  

---

## 🛠️ Tech Stack
- **Frontend:** [Streamlit](https://streamlit.io) (Python-based rapid prototyping)  
- **AI Models:** [OpenAI GPT](https://platform.openai.com/), Whisper, DALL·E  
- **Backend:** Python (FastAPI optional for scaling)  
- **Other Tools:** SpeechRecognition, Pyttsx3 (TTS), Pydantic  

---

## 🚀 Quick Start
```bash
# 1. Clone the repo
git clone https://github.com/<YOUR-GITHUB-USERNAME>/Disability-AI.git
cd Disability-AI

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create a .env file with your API key
OPENAI_API_KEY=your_api_key_here

# 4. Run the prototype
streamlit run app.py
