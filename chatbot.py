"""FAQ matching logic for the Student Helpdesk Chatbot.

The chatbot retrieves a saved answer; it does not invent answers.  Questions
are cleaned with NLTK and compared using TF-IDF cosine similarity.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


DEFAULT_DATA_PATH = Path(__file__).with_name("faqs.json")
FALLBACK_ANSWER = (
    "I could not find a confident answer to that question. "
    "Please try different wording or contact the Student Helpdesk."
)


@dataclass(frozen=True)
class ChatbotResponse:
    """The answer returned by the FAQ matcher."""

    answer: str
    score: float
    matched_question: str | None


class FAQChatbot:
    """Match student questions to the closest prepared FAQ."""

    def __init__(self, data_path: str | Path = DEFAULT_DATA_PATH, minimum_score: float = 0.22):
        self.data_path = Path(data_path)
        self.minimum_score = minimum_score
        self.faqs = self._load_faqs()
        self.stemmer = PorterStemmer()

        self.search_questions: list[str] = []
        self.question_to_faq: list[dict[str, Any]] = []
        for faq in self.faqs:
            variations = [faq["question"], *faq.get("alternate_questions", [])]
            for question in variations:
                self.search_questions.append(question)
                self.question_to_faq.append(faq)

        processed_questions = [self.preprocess(question) for question in self.search_questions]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
        self.question_vectors = self.vectorizer.fit_transform(processed_questions)

    def _load_faqs(self) -> list[dict[str, Any]]:
        """Load and validate the local FAQ data."""
        with self.data_path.open(encoding="utf-8") as file:
            faqs = json.load(file)

        if not isinstance(faqs, list) or not faqs:
            raise ValueError("faqs.json must contain a non-empty list of FAQs.")

        for index, faq in enumerate(faqs, start=1):
            if not isinstance(faq, dict) or not faq.get("question") or not faq.get("answer"):
                raise ValueError(f"FAQ entry {index} must include a question and answer.")
            if "alternate_questions" in faq and not isinstance(faq["alternate_questions"], list):
                raise ValueError(f"FAQ entry {index} has invalid alternate questions.")

        return faqs

    def preprocess(self, text: str) -> str:
        """Lowercase, tokenize, remove stop words, and stem a question.

        ``wordpunct_tokenize`` and ``PorterStemmer`` work without downloading
        extra NLTK language data, which keeps this project easy to run.
        """
        tokens = wordpunct_tokenize(text.lower())
        meaningful_tokens = [
            self.stemmer.stem(token)
            for token in tokens
            if token.isalpha() and token not in ENGLISH_STOP_WORDS
        ]
        return " ".join(meaningful_tokens)

    def ask(self, user_question: str) -> ChatbotResponse:
        """Return the best matching answer, or a safe fallback."""
        cleaned_question = self.preprocess(user_question)
        if not cleaned_question:
            return ChatbotResponse(
                answer="Please enter a question using a few words, such as 'How do I reset my password?'",
                score=0.0,
                matched_question=None,
            )

        user_vector = self.vectorizer.transform([cleaned_question])
        scores = cosine_similarity(user_vector, self.question_vectors).flatten()
        best_index = int(scores.argmax())
        best_score = float(scores[best_index])

        if best_score < self.minimum_score:
            return ChatbotResponse(
                answer=FALLBACK_ANSWER,
                score=best_score,
                matched_question=None,
            )

        best_faq = self.question_to_faq[best_index]
        return ChatbotResponse(
            answer=best_faq["answer"],
            score=best_score,
            matched_question=best_faq["question"],
        )

    def example_questions(self, limit: int = 6) -> list[str]:
        """Return a small set of useful starter questions for the UI."""
        return [faq["question"] for faq in self.faqs[:limit]]
