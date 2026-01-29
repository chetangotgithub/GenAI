from string.templatelib import Template
from  langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate

import dotenv

dotenv.load_dotenv()

client = OpenAI()

template = PromptTemplate(input_variables=["topic"], template="Explain the following topic in simple terms: {topic}")

prompt1 = template.format(topic="the theory of relativity")
prompt2 = template.format(topic="tesla energy generation by tesla towers")

print(client.invoke(prompt1))
print(client.invoke(prompt2))
