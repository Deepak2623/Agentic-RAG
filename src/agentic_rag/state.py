from typing import List, TypedDict

class AgentState(TypedDict):
    question: str
    generation: str
    documents: List[str]
    search_needed: bool