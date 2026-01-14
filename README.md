# 🤖 AI Interview Coach

An AI-powered Interview Practice Application built using **Streamlit**, **Django**, and **LLMs**.  
This app simulates real AI/ML interviews by asking questions, evaluating answers, and giving instant feedback.

---

## 🚀 Features

- 📌 Topic-based interview questions (ML, DL, NLP, LLMs, Python)
- 🎯 Difficulty levels: Easy, Medium, Hard
- 🧠 AI-generated interview questions
- 📊 Answer evaluation with score & feedback
- ➡️ Next Question flow (no repetition)
- 💻 Interactive Streamlit UI

---

## 🏗️ Tech Stack

- **Frontend:** Streamlit  
- **Backend:** Django  
- **AI Model:** OpenAI LLM  
- **Language:** Python  
- **Version Control:** Git & GitHub  

---

## 📂 Project Structure

AI Interviewer/
│
├── streamlit_app.py # Streamlit UI
├── ai_interview_bot/
│ ├── manage.py
│ ├── chatbot/
│ │ ├── ai_engine.py # LLM logic
│ │ ├── prompts.py # Prompt templates
│ │ ├── views.py
│ │ └── models.py
│
├── README.md
├── requirements.txt
└── .gitignore


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Arvind-sta/ai-interview-coach.git
cd ai-interview-coach

### 2️⃣ Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

### 3️⃣ Install dependencies
pip install -r requirements.txt

### 4️⃣ Set OpenAI API Key
OPENAI_API_KEY=your_api_key_here

### 5️⃣ Run Streamlit App
streamlit run streamlit_app.py

### 🧠 How It Works
- User selects topic & difficulty
- AI generates an interview question
- User submits an answer
- AI evaluates the answer with feedback
- User moves to the next question

###📌 Future Improvements
- Adaptive difficulty based on score
- Progress tracking & analytics
- Coding interview questions
- Deployment on Streamlit Cloud

###👨‍💻 Author
**Arvind**
- AI / Backend Enthusiast


---

## ✅ STEP 3: COMMIT README CHANGES

In terminal:

```bash
git add README.md
git commit -m "Add professional README"
git push
