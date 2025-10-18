from typing import List
from pydantic import BaseModel, Field

class Source(BaseModel):
    '''Schema for a source used by the agent.'''
    url: str = Field(..., description="The URL of the source.")

class AgentResponse(BaseModel):
    '''Schema for the agent's response.'''
    answers: List[str] = Field(
        ...,
        description="A list of final answer texts, where each string represents one of the answer in final answers."
    )
    sources: List[Source] = Field(...,default_factory=list ,description="List of sources used to generate the answer.")