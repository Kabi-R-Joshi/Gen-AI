from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b"
)
messages=[
    SystemMessage(content="YOu are a helpful assitant"),
    HumanMessage(content="Tell me about langchain")
]
result= model.invoke(messages)

messages.append(AIMessage(result.content))
print(messages)