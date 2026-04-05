# 🤖 AI Agent Learning System

An **agent-based AI application** that generates and evaluates educational content using the **Google Gemini API**.
This system demonstrates a simple yet scalable **multi-agent architecture** with automated feedback and refinement.

---

## 🚀 Features

* 🧠 **Generator Agent**
  Creates grade-appropriate explanations and MCQs.

* 🔍 **Reviewer Agent**
  Evaluates content based on:

  * Age appropriateness
  * Concept correctness
  * Clarity

* 🔄 **Refinement Loop**
  Automatically improves content if review fails (1-pass).

* 💻 **Interactive UI (Streamlit)**
  Displays:

  * Generated content
  * Reviewer feedback
  * Refined output

* ⚡ **Fully AI-powered (No Hardcoding)**

---

## 🧠 System Architecture

```
User Input (Grade + Topic)
        │
        ▼
Generator Agent (Gemini API)
        │
        ▼
Structured JSON Output
        │
        ▼
Reviewer Agent (Gemini API)
        │
        ▼
Pass ✅ -------- Fail ❌
   │                │
   │                ▼
   │         Refinement (1 pass)
   │                │
   └───────────────►▼
              Final Output
```

---

## 📁 Project Structure

```
ai-agent-learning-system/
│
├── venv/                  # Virtual environment (ignored in Git)
├── agents.py              # Generator & Reviewer agents
├── pipeline.py            # Agent orchestration logic
├── app.py                 # Streamlit UI
├── .env                   # API key (not pushed to GitHub)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/ronakghosh/ai-agent-learning-system.git
cd ai-agent-learning-system
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
```

---

### 3️⃣ Activate Environment

**Windows (CMD):**

```
venv\Scripts\activate.bat
```

**PowerShell:**

```
venv\Scripts\Activate.ps1
```

---

### 4️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 5️⃣ Add API Key

Create a `.env` file in the root directory:

```
GEMINI_API_KEY=your_api_key_here
```

Get your free API key from:
https://aistudio.google.com/app/apikey

---

### 6️⃣ Run the Application

```
streamlit run app.py
```

---

## 🖥️ UI Overview

The interface allows you to:

* Select grade level
* Enter a topic
* Run the AI agent pipeline
* View:

  * 📘 Generated content
  * 🧠 Reviewer feedback
  * ✨ Refined output (if applicable)

---

## 📊 Example Input

```json
{
  "grade": 4,
  "topic": "Types of angles"
}
```

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Google Gemini API
* python-dotenv

---

## 🔮 Future Improvements

* Multi-step refinement loop
* Agent memory & context tracking
* Performance scoring dashboard
* Cloud deployment

---

## 👨‍💻 Author

**Ronak Ghosh**

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
