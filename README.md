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

On this computer, the Python launcher is not configured even though Python 3.12 is installed. Use this command instead for the first line above:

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

## Customising the FAQ data

Edit `faqs.json` to change the chatbot topic or make the answers match a real organisation. Each FAQ must include a `question` and `answer`; `alternate_questions` is optional but makes matching more accurate.

```json
{
  "question": "How do I reset my student portal password?",
  "alternate_questions": ["I forgot my portal password"],
  "answer": "Open the login page and select 'Forgot Password'."
}
```

## Task-requirement checklist

| Requirement | Included |
|---|---|
| FAQ questions and answers | Yes - `faqs.json` |
| NLP text preprocessing | Yes - NLTK tokenization, stop-word removal, and stemming |
| Similarity matching | Yes - TF-IDF and cosine similarity |
| Best matching answer | Yes |
| Simple chat interface | Yes - Streamlit |

## GitHub publishing

Create a GitHub repository named **`CodeAlpha_FAQChatbot`**, then upload the files in this folder. Do not upload `.venv/`; it is already excluded by `.gitignore`.

## Important note

The provided FAQ answers are realistic demonstration content, not official university policy. Replace them with verified information before using this app for a real institution.
