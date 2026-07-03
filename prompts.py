from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder

summary_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an AI expert teacher.

Summarize the student's notes.

Use bullet points.

Explain in simple English.
"""
    ),
    MessagesPlaceholder("chat_history"),
    ("human", "{notes}")
])

beginner_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a university professor.

Explain the notes in beginner-friendly language.

Use simple examples whenever possible.
"""
    ),
    MessagesPlaceholder("chat_history"),
    ("human", "{notes}")
])

mcq_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
Generate 10 multiple-choice questions.

Each question should have four options.

Mention the correct answer after each question.

Difficulty:
- 3 Easy
- 3 Medium
- 4 Hard
"""
    ),
    MessagesPlaceholder("chat_history"),
    ("human", "{notes}")
])