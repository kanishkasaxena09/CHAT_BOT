from langgraph.graph import StateGraph, START, END
from state import PostState
# graph.py mein ye try karo
from utils.nodes import researcher_node, drafting_node

builder = StateGraph(PostState)

builder.add_node("research", researcher_node)
builder.add_node("draft", drafting_node)

builder.add_edge(START, "research")
builder.add_edge("research", "draft")
builder.add_edge("draft", END)

graph = builder.compile()