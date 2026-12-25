from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template="Give 5 {topic} name",
    input_variables={"topic"}
)

model = ChatGroq(
    model="openai/gpt-oss-120b"
)
parser = StrOutputParser()
chain = prompt | model | parser 

result =chain.invoke({'topic' : "Girls"})
print(result)

chain.get_graph().print_ascii()  # this tell us how the change is connected 