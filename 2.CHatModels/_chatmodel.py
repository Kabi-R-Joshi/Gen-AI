from langchain_groq import ChatGroq
from dotenv import load_dotenv 

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b",temperature=1.5 ,max_completion_tokens=10) # temperature bhaneko la kati creativity response chahiyo 
# 0-2 samma hunxa yesko value ,  max no of token is 10 tyo bhanda badhi use hunnna

response= llm.invoke("Suggest me 5 Indian Women Names")

print(response.content)
