from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b"
)
chat_history=[
    SystemMessage(content="you are a helpful AI assistant")] # for saving the chat history
while True:
    user_input= input("Me : ");
    chat_history.append(HumanMessage(content=user_input)) # for saving eveyr input
    if(user_input== "exit"):
        break
    result= model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content)) # for saving every output 
    print("AI : ", result.content)

