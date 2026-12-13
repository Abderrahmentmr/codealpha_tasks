# Student Helpdesk FAQ Chatbot

A simple web chatbot that answers common student-support questions. It uses NLP preprocessing, TF-IDF, and cosine similarity to find the most relevant saved FAQ answer.

This project was built for **CodeAlpha Artificial Intelligence - Task 2: Chatbot for FAQs**.

## What it does

1. A user types a student-support question.
2. NLTK cleans the text: it lowercases, tokenizes, removes common stop words, and stems words.
3. The app turns the saved FAQ questions and the user's question into TF-IDF vectors.
4. Cosine similarity finds the closest FAQ.
5. The chatbot displays that FAQ's saved answer, or a safe fallback when it is not confident.

The chatbot is intentionally a **retrieval-based chatbot**. It returns prepared answers rather than inventing information.

## Features

- 20 prepared student-helpdesk FAQs with alternate phrasings
- NLTK tokenization and stemming without downloading extra language data
- TF-IDF and cosine-similarity question matching
- A confidence threshold that avoids unreliable answers
- Chat-style Streamlit interface with starter questions
- Local-only project: no API key, account, model download, or training needed
- Offline unit tests for the matching logic

## Project structure

```text
CodeAlpha_FAQChatbot/
├── app.py              # Streamlit web interface
├── chatbot.py          # NLP preprocessing and FAQ matching logic
├── faqs.json           # Questions, alternate phrasings, and answers
├── test_chatbot.py     # Automated tests
├── requirements.txt    # Required Python packages
└── README.md
```

## Run locally

### 1. Create and activate a virtual environment

```powershell
# Use this command if `python` or `py` works normally on your computer.
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m venv .venv
```

### 2. Install packages

```powershell
pip install -r requirements.txt
```

### 3. Start the chatbot

```powershell
python -m streamlit run app.py
```

Streamlit will print a local address, normally `http://localhost:8501`. Open it in your browser and ask a question.

## Run the tests

```powershell
python -m unittest test_chatbot.py
```

## Example questions

- `I forgot my portal password`
- `When are my exams?`
- `How can I pay my tuition fees?`
- `Where can I find my course materials?`
- `I need proof that I am a student`





