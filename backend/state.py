from typing import List, TypedDict

class GraphState(TypedDict):
    question: str
    intent: str
    answer: str
    handled_by: str
    history: List[str]
