from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableParallel

load_dotenv()

prompt = PromptTemplate(
    template="Give me a joke about {topic}",
    input_variables={'topic'}
)

model = ChatGroq(
    model="openai/gpt-oss-120b"
)
parser =StrOutputParser();

chain= prompt| model| parser

result= chain.invoke({'topic': 'Food'})

print(result)
