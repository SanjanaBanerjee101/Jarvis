# 🧠 Jarvis – AI Voice Assistant  

Jarvis is a simple Python-based voice assistant powered by **Google Gemini API**.  
It listens to your voice 🎙️, understands commands 💬, and speaks back 🔊.  

---

## 🚀 Features  
- 🎙️ Speech-to-text (voice input)  
- 💬 AI-powered responses with Gemini  
- 🔊 Text-to-speech output  
- 🛠️ Easy to extend with custom commands  

---

## 📦 Installation  

Clone the repository:  
```bash
git clone https://github.com/SanjanaBanerjee101/Jarvis.git
cd Jarvis

Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows

Install dependencies:
pip install -r requirements.txt

🔑 API Key Setup
Create a .env file in the project root with the following line:
GEMINI_API_KEY=your_api_key_here

The script will automatically load this key.

▶️ Run Jarvis
python main.py


Example Usage
Jarvis: What can I do for you?
You: Tell me a joke.
Jarvis: Why don’t scientists trust atoms? Because they make up everything!


Project Structure:

Jarvis/
│── main.py          # Entry point
│── requirements.txt # Dependencies
│── .env             # API key (ignored in git)
│── .gitignore
│── README.md


