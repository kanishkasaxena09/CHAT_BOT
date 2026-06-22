from typing import TypedDict, Annotated, List
import operator

class PostState(TypedDict):
    topic: str
    research_results: str
    draft: str
    messages: Annotated[List, operator.add]