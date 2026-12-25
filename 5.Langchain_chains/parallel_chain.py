from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

prompt1 = PromptTemplate(
    template="Tell me about {text}",
    input_variables=["text"]
)
prompt2= PromptTemplate(
    template="give me quiz for this {text}",
    input_variables=["text"]
)

prompt3 = PromptTemplate(
    template="Merge the topic summary and quiz together: {notes} and {quiz}",
    input_variables=["notes", "quiz"]
)

model1 = ChatGroq(
    model="openai/gpt-oss-120b"
)

model2 = ChatGroq(
    model="openai/gpt-oss-120b"
)

parser = StrOutputParser()

parallel = RunnableParallel({
    "notes": prompt1 | model1 | parser, 
    "quiz": prompt2 | model2 | parser
    
})

merge_model = parallel | prompt3 | model1 | parser


paragraph = """LangChain is an open-source framework used to develop applications powered by Large Language Models (LLMs).
It simplifies the process of connecting language models with external tools and data sources.
LangChain supports different AI providers, including OpenAI, Google Gemini, and Groq.
It provides a standard interface for interacting with various language models.
Developers can use LangChain to build chatbots and conversational AI applications.
It supports prompt templates for creating structured instructions for language models.
Prompt templates help developers reuse prompts with different input values.
LangChain uses chains to connect multiple components into a single workflow.


"""

result =merge_model.invoke({'text' : paragraph})
#print(result)

merge_model.get_graph().print_ascii()  # this tell us how the change is connected 