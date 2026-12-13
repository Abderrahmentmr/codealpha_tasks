"""Small offline tests for the FAQ matching logic."""

import unittest

from chatbot import FAQChatbot, FALLBACK_ANSWER


class FAQChatbotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.bot = FAQChatbot()

    def test_password_question_finds_password_answer(self) -> None:
        response = self.bot.ask("I forgot my password for the student website")
        self.assertIn("Forgot Password", response.answer)
        self.assertIsNotNone(response.matched_question)

    def test_exam_question_finds_exam_timetable(self) -> None:
        response = self.bot.ask("When are my exams?")
        self.assertIn("exam timetable", response.answer.lower())

    def test_unrelated_question_uses_fallback(self) -> None:
        response = self.bot.ask("What is the best pizza topping?")
        self.assertEqual(response.answer, FALLBACK_ANSWER)
        self.assertIsNone(response.matched_question)

    def test_empty_question_requests_more_information(self) -> None:
        response = self.bot.ask("...")
        self.assertIn("Please enter a question", response.answer)


if __name__ == "__main__":
    unittest.main()
