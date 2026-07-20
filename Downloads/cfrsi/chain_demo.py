from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import JsonOutputParser


# Load API key
load_dotenv()


# Step 1: Create Prompt
prompt = PromptTemplate(
    template = 'write 3 line about {topic}',
    input_variables = ['topic']
)

# step 2: load Model
model = ChatGroq(
    model="llama-3.3-70b-versatile"   # or any valid Groq model
)
# step3: Output Parser

parser = JsonOutputParser()

# Step 4: Create Chain
chain = prompt | model | parser

#step 5 : run chain
result = chain.invoke({'topic':'Anaconda'})

#step 6: get o/p
print(result)










parser = JsonOutputParser()

