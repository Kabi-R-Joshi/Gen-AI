from langchain_groq import ChatGroq # This connect the langchain with  the open AI
from dotenv import load_dotenv  # it load secrect code form .env to us

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")

response= llm.invoke("What is the capital of India") # we can communicate wih this particular model -> this invoke will hit the model 
#  and give this prompt to the model and the reply will generate by the model and it will give us that and store that on a variable. 

print(response.content)
