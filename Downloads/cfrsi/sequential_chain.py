from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser


# Load API key
load_dotenv()

#step 2 crete prompt

prompt1 = PromptTemplate(
    template  = 'generate a details report on {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template='Generate a 5 pointer summery from the following text \n  {topic}',
    input_variables=  ['topic']
)

model = ChatGroq(
    model="llama-3.3-70b-versatile"

)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic': 'Employment in India'})
print(result)

chain.get_graph().print_ascii()