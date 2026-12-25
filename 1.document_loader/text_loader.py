from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

parser = StrOutputParser();

model = ChatGroq(
    model="openai/gpt-oss-120b"
)

loader = TextLoader("text.txt", encoding="utf-8")

docs= loader.load()

prompt = PromptTemplate(
    template="Tell me summary of this {poem}",
    input_variables=['poem']
)
chain= prompt | model | parser


# print(docs)

# print(type(docs)) # kun type ko ho bhanera herna // List
# print(len(docs)) # to check how much docs // 
# print(docs[0]); # for extracting first full docs; // combination of both page content and meta data
# print(docs[0].page_content) # this is used for giving the docs to chain
# print(docs[0].metadata) # this is simply the meta deta

result= chain.invoke({'poem': docs[0].page_content})

print(result)

