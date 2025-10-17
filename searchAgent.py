from langchain_core.prompts import PromptTemplate
# Import the standard LangChain ReAct agent creation function
from langchain.agents import create_react_agent 
from dotenv import load_dotenv
# Explicitly use your model class: ChatVertexAI
from langchain_google_vertexai import ChatVertexAI
from langchain_tavily import TavilySearch
from langchain import hub
from langchain.agents import AgentExecutor

import os
import sys
import traceback

# --- Setup ---
load_dotenv()

# 1. Define the LLM using ChatVertexAI, as requested
# The model name is loaded from your environment variables (e.g., gemini-2.5-flash)
llm = ChatVertexAI(
    model_name=os.getenv("model_name_env"),
    project=os.getenv("project_id"),
    location=os.getenv("model_location"),
    temperature=0.2,
)
 
# 2. Define the Tools
tools = [TavilySearch()]

# 3. Pull the specific ReAct prompt template you originally wanted
# This is a string-based prompt that expects the model to output a specific format (Thought/Action/Observation)
react_prompt = hub.pull("hwchase17/react")

# 4. Create the Agent
# We use the standard 'create_react_agent' from langchain.agents.
# This function knows how to correctly insert the tools and the scratchpad 
# into the "hwchase17/react" string prompt format for the ChatVertexAI model to follow.
agent = create_react_agent(llm, tools, react_prompt)

# 5. Create the Executor (The Loop Manager)
# This handles the multi-step process: Model output -> Run Tool -> Get Observation -> Repeat.
agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    verbose=True,
    handle_parsing_errors=True,  # <-- THIS IS THE CRUCIAL FIX
    max_iterations=5
)

# Assign to your variable name
chain = agent_executor


def main():
    if not all(os.getenv(var) for var in ["model_name_env", "project_id", "model_location"]):
        print("Please ensure environment variables (model_name_env, project_id, model_location) are set.")
        sys.exit(1)

    # Confirmation that your specific model is being used
    print(f"Using model: {llm.model_name} on Vertex AI")
    print(f"Using tools: {[tool.name for tool in tools]}")

    try:
        # The AgentExecutor expects the input in a dictionary format
        result = chain.invoke(
            input={"input":"Search 5 controversial/Entertainment news that can be used to post on my twitter account which can get high engagement"}
        )
        print("\n--- Final Result (Tweet-Ready News) ---")
        # The final answer is in the 'output' key of the result dictionary
        print(result["output"])
    except Exception as e:
        print("\n--- Error Occurred ---")
        print("Error occurred:", e)
        traceback.print_exc()

if __name__ == "__main__":
    main()
 
