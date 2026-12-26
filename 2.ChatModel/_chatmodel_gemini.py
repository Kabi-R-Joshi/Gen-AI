from langchain_google_genai import ChatGoogleGenerativeAI # this is the package name for the gemini
from dotenv import load_dotenv 

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash") 

response= llm.invoke("Suggest me 5 Indian Women Names")

print(response.content)
