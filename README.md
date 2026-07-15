# ✍️ ToneShift: Audience-Aware Rewriter

ToneShift is an AI-powered web application that rewrites text for different tones and target audiences while preserving the original meaning.

It uses Google's Gemini API for intelligent rewriting and Sentence Transformers for semantic similarity checking.

---

## 🚀 Features

- Rewrite text into multiple tones
  - Formal
  - Casual
  - Friendly
  - Professional
  - Child-Friendly
  - Executive Summary

- Audience-aware rewriting
  - General
  - Students
  - Kids
  - Teachers
  - Executives

- Adjustable text length
  - Short
  - Medium
  - Long

- Adjustable formality level

- Side-by-side comparison
  - Original Text
  - Rewritten Text

- Back Translation Check

- Semantic Meaning Preservation Score

- Download rewritten text

- Clean Streamlit interface

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Sentence Transformers
- scikit-learn
- python-dotenv

---

## 📂 Project Structure

```
ToneShift/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── assets/
├── screenshots/
│
└── utils/
    ├── llm.py
    ├── prompts.py
    ├── similarity.py
    ├── back_translation.py
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project

```bash
cd ToneShift
```

Create virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

(Add screenshots after deployment.)

---

## 🎯 Future Improvements

- Rewrite history
- PDF export
- More AI models
- More writing styles
- Multi-language support

---

## 👨‍💻 Author

Aman Yadav

B.Tech Computer Science Engineering

Lovely Professional University
