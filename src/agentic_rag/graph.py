from langgraph.graph import END, StateGraph, START
from .state import AgentState
from .nodes import retrieve_node, grade_documents, web_search_node, generate_node

def decide_to_generate(state: AgentState):
    if state["search_needed"]:
        return "web_search"
    return "generate"

workflow = StateGraph(AgentState)

workflow.add_node("retrieve", retrieve_node)
workflow.add_node("grade_docs", grade_documents)
workflow.add_node("web_search", web_search_node)
workflow.add_node("generate", generate_node)

workflow.add_edge(START, "retrieve")
workflow.add_edge("retrieve", "grade_docs")
workflow.add_conditional_edges(
    "grade_docs",
    decide_to_generate,
    {"web_search": "web_search", "generate": "generate"}
)
workflow.add_edge("web_search", "generate")
workflow.add_edge("generate", END)

# THE APP LIVES HERE
app = workflow.compile()