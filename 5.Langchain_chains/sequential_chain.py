from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template="Give 5 {topic} name",
    input_variables={"topic"}
)
prompt2= PromptTemplate(
    template="Tell me Average age of {text}",
    input_variables={"text"}
)

model = ChatGroq(
    model="openai/gpt-oss-120b"
)
parser = StrOutputParser()
chain = prompt1 | model | parser | prompt2 |model | parser

result =chain.invoke({'topic' : "Girls"})
print(result)

# chain.get_graph().print_ascii()  # this tell us how the change is connected 