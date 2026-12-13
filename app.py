"""Streamlit interface for the Student Helpdesk FAQ Chatbot."""

from __future__ import annotations

import streamlit as st

from chatbot import FAQChatbot


st.set_page_config(page_title="Student Helpdesk FAQ Chatbot", page_icon="🎓", layout="centered")


@st.cache_resource
def load_chatbot() -> FAQChatbot:
    """Load the local FAQ matcher once per app session."""
    return FAQChatbot()


def add_message(role: str, content: str, **extra: object) -> None:
    """Store one chat message in Streamlit session state."""
    st.session_state.messages.append({"role": role, "content": content, **extra})


def answer_question(bot: FAQChatbot, question: str) -> None:
    """Render and save the user's question and the matching FAQ answer."""
    add_message("user", question)
    with st.chat_message("user"):
        st.write(question)

    response = bot.ask(question)
    add_message(
        "assistant",
        response.answer,
        score=response.score,
        matched_question=response.matched_question,
    )
    with st.chat_message("assistant"):
        st.write(response.answer)
        if response.matched_question:
            st.caption(
                f"Matched FAQ: {response.matched_question} "
                f"(confidence: {response.score:.0%})"
            )


bot = load_chatbot()

st.title("🎓 Student Helpdesk FAQ Chatbot")
st.write("Ask a question about registration, fees, courses, accounts, or student services.")
st.caption("This chatbot finds the closest answer from its prepared FAQ list. It does not make up policies.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I can help with common student-support questions. What would you like to know?",
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message.get("matched_question"):
            st.caption(
                f"Matched FAQ: {message['matched_question']} "
                f"(confidence: {message['score']:.0%})"
            )

st.markdown("#### Try an example")
example_question = None
columns = st.columns(2)
for index, question in enumerate(bot.example_questions()):
    if columns[index % 2].button(question, key=f"example_{index}", use_container_width=True):
        example_question = question

typed_question = st.chat_input("Type your question here...")
question_to_answer = typed_question or example_question

if question_to_answer:
    answer_question(bot, question_to_answer)

with st.sidebar:
    st.header("About this project")
    st.write("Built with NLTK preprocessing, TF-IDF, and cosine similarity.")
    st.write(f"Prepared FAQs: {len(bot.faqs)}")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat cleared. What would you like to know?",
            }
        ]
        st.rerun()

    with st.expander("How it works"):
        st.write(
            "Your question is cleaned and compared with saved FAQ questions. "
            "The app returns the answer belonging to the closest confident match."
        )
