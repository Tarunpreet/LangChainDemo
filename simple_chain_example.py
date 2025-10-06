from langchain_core.prompts import PromptTemplate
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from langchain_google_vertexai import VertexAI
import os

load_dotenv()

llm = VertexAI(
    model_name=os.getenv("model_name_env"),
    project=os.getenv("project_id"),
    location=os.getenv("model_location"),
    temperature=0.2,
)

topic='Cricket'
number=3

template = """Suggest {number} creative and catchy blog post titles for a blog about {topic}"""
prompt = PromptTemplate(template=template, input_variables=["topic","number"])
 
chain=prompt | llm
response=chain.invoke({"topic":topic,"number":number})
print("AI Response:- ",response)


