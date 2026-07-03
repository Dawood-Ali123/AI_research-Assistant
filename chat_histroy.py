from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
Chat_History=[]
def  add_user_message(message):
    Chat_History.append(HumanMessage(content=message))
def add_ai_message(message):
    Chat_History.append(AIMessage(content=message))
def get_chat_history():
    return Chat_History
def clear_chat_history():
    Chat_History.clear()