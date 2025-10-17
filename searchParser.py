from langchain_core.prompts import PromptTemplate
# Import the standard LangChain ReAct agent creation function
from langchain.agents import create_react_agent 
from dotenv import load_dotenv
# Explicitly use your model class: ChatVertexAI
from langchain_google_vertexai import ChatVertexAI
 #changes llm output to pydantic schema
from langchain_core.output_parsers.pydantic import PydanticOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import ChatPromptTemplate
from langchain_tavily import TavilySearch
from langchain import hub
from prompt import REACT_PROMPT
from langchain.agents import AgentExecutor
from schema import AgentResponse

import os
import sys
import traceback

# --- Setup ---
load_dotenv()


llm = ChatVertexAI(
    model_name=os.getenv("model_name_env"),
    project=os.getenv("project_id"),
    location=os.getenv("model_location"),
    temperature=0.2,
)
 

tools = [TavilySearch()]

# Define the output parser to enforce the response schema so that the final output adheres to the AgentResponse structure
outputParser=PydanticOutputParser(pydantic_object=AgentResponse)

# 3. Pull the specific ReAct prompt template you originally wanted
# This is a string-based prompt that expects the model to output a specific format (Thought/Action/Observation)
react_prompt_format_instructions = PromptTemplate(template=REACT_PROMPT, input_variables=["tools","tool_names","input","agent_scratchpad"]
).partial(format_instructions=outputParser.get_format_instructions()) 
#outputParser's format instructions  tells llm to format final answer according to given json schema(example build from our pydantic class which we gave to output parser).
#We are using partial instead of passing all variables in input variables as agent wont pass format instructions directly when invoking prompt.



# 4. Create the Agent
# We use the standard 'create_react_agent' from langchain.agents.
# This function knows how to correctly insert the tools and the scratchpad 
agent = create_react_agent(llm, tools, react_prompt_format_instructions)

# 5. Create the Executor (The Loop Manager)
# This handles the multi-step process: Model output -> Run Tool -> Get Observation -> Repeat.
agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    verbose=True,
    handle_parsing_errors=True,  # <-- THIS IS THE CRUCIAL FIX
    max_iterations=15,  # <-- INCREASED TO 6 FOR A SAFETY BUFFER
    stop=["\nFinal Answer:", "Final Answer:", "\n```json", "```json", "Invalid Format"]
)

# Assign to your variable name
chain = agent_executor


def main():
    # Confirmation that your specific model is being used
    print(f"Using model: {llm.model_name} on Vertex AI")
    print(f"Using tools: {[tool.name for tool in tools]}")

    try:
        # The AgentExecutor expects the input in a dictionary format
        result = chain.invoke(
            input={"input":"Search 5 controversial/Entertainment news that can be used to post on my twitter account which can get high engagement"}
        )
        final_response=outputParser.parse(result["output"])  # Ensure that the output json string adheres to the AgentResponse python schema removing extra text if any.
        print("\n--- Final Result (Tweet-Ready News) ---")
        # The final answer is in the 'output' key of the result dictionary
        print(final_response.model_dump_json(indent=2))
    except Exception as e:
        print("\n--- Error Occurred ---")
        print("Error occurred:", e)
        traceback.print_exc()

if __name__ == "__main__":
    main()
 
