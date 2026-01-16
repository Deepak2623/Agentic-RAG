from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults

# FREE LLM (Groq)
llm = ChatGroq(
    model="llama-3.1-8b-instant",  # fast + free
    temperature=0
)

# FREE web search
search = TavilySearchResults(max_results=3)

def retrieve_node(state):
    print("---NODE: RETRIEVING---")
    return {
        "documents": ["Google was founded in 1998."],
        "question": state["question"]
    }

def grade_documents(state):
    print("---NODE: GRADING---")
    search_needed = "2026" in state["question"]
    return {"search_needed": search_needed}

def web_search_node(state):
    print("---NODE: TAVILY SEARCHING---")
    results = search.invoke(state["question"])
    documents = [r["content"] for r in results]
    return {"documents": documents}

def generate_node(state):
    print("---NODE: GENERATING---")
    context = "\n\n".join(state["documents"])
    prompt = f"""
    Use the context to answer the question.

    Context:
    {context}

    Question:
    {state['question']}
    """
    res = llm.invoke(prompt)
    return {"generation": res.content}
