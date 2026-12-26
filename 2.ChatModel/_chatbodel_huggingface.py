from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv 

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
) 
model=ChatHuggingFace(llm=llm)
# response= llm.invoke("Suggest me 5 Indian Women Names")

response= model.invoke("Suggest me 5 Indian Women Names")
print(response.content)
