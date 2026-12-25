from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field
from typing import Literal


load_dotenv()

parser = StrOutputParser()

class feedback(BaseModel):
    sentiment: Literal['Positive', 'Negative'] = Field(description='Give the sentiment of feedback')

parser2= PydanticOutputParser(pydantic_object=feedback)


prompt = PromptTemplate(
    template="Classify the statement into positive or negaitve feedback \n {feedback} \n {format_instruction}",
    input_variables=["feedback"],
    partial_variables={'format_instruction': parser2.get_format_instructions()}
)

prompt2 = PromptTemplate(
    template="write an appropriate response for this positive feedback \n {feedback}",
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template="write an appropriate response for this Negative feedback \n {feedback}",
    input_variables=['feedback']
)


model = ChatGroq(
    model="openai/gpt-oss-120b"
)


chain = prompt | model | parser2

# result= chain.invoke({'feedback': 'This is a okei headphone'}).sentiment

# print(result)

branch_chain= RunnableBranch(
    (lambda x: x.sentiment =='Positive' , prompt2 | model | parser),
    (lambda x: x.sentiment =='Negative' , prompt3 | model | parser),
    RunnableLambda( lambda x : "Could not find Sentiment")
)

final= chain | branch_chain

result= final.invoke({'feedback': 'This is a worst headphone'})

print(result)

