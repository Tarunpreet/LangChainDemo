REACT_PROMPT = """
Answer the following questions as best you can. You have access to the following tools:

{tools}

You must adhere to the following format strictly:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat max 5 times)
If we dont have Final answer yet always start next line with Thought and after that Action.

If we dont have Final answer yet always start next line with Thought and after that Action.

Once you have gathered all necessary information, you must conclude with a final thought and the final structured answer, adhering to the following **STRICT** sequence:

1.  Final Thought: End your reasoning with the exact phrase: "I now know the final answer"
2.  Final Answer: **Immediately** on the next line, output the required prefix "**Final Answer:** " followed by the start of the JSON markdown block (`\n`**`Final Answer: ```json`**`).

The JSON block MUST strictly conform to the Format Instruction.

Format Instruction:
{format_instructions}

---
Begin!

Question: {input}
Thought:{agent_scratchpad}
"""