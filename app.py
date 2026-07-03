import streamlit as st
from lllm import llm
from prompts import summary_prompt,beginner_prompt,mcq_prompt
from chat_histroy import (add_ai_message,add_user_message,get_chat_history,clear_chat_history)
st.set_page_config(
    page_title="AI STUDY ASSISTANT",
    page_icon="📚",
    layout="wide"
)
st.title("📚 AI Study Assistant")
notes=st.text_area("Place your notes here",
                   height=250
                   )
col1,col2,col3,col4=st.columns(4)
with col1:
    summary_btn=st.button("📝 Summarize")
with col2:
    beginner_btn=st.button("🎓 Beginner")
with col3:
    mcq_btn=st.button("❓ Generate MCQs")
with col4:
    clear_btn = st.button("🗑 Clear Chat")
if clear_btn:
    clear_chat_history()
    st.success("Chat history cleared")
if summary_btn:
    add_user_message(notes)
    prompt=summary_prompt.invoke(
        {
            "notes":notes,
            "chat_history":get_chat_history()
        }
    )
    response=llm.invoke(prompt)
    add_ai_message(response.content)
    st.subheader("📝 Summary")
    st.write(response.content)
if beginner_btn:
    add_user_message(notes)
    prompt=beginner_prompt.invoke(
        {
        "notes":notes,
        "chat_history":get_chat_history()
        }
    )
    response=llm.invoke(prompt)
    add_ai_message(response.content)
    st.subheader("🎓 Beginner Explanation")
    st.write(response.content)
if mcq_btn:
    add_user_message(notes)
    prompt=mcq_prompt.invoke(
        {
            "notes":notes,
            "chat_history":get_chat_history()
        }
    )
    response=llm.invoke(prompt)
    add_ai_message(response.content)
    st.subheader("❓ MCQs")
    st.write(response.content)
st.divider()
st.subheader("Conversation History")
for message in get_chat_history():
    if message.type=="human":
        with st.chat_message("user"):
            st.write(message.content)
    else:
        with st.chat_message("assistant"):
            st.write(message.content)
