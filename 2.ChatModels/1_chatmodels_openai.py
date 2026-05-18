from pyexpat import model

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

module = ChatOpenAI(model='gpt-4')

result = model.invoke("what is the capital of India")
print(result)