from typing import TypedDict, Literal

from langgraph.graph import StateGraph, START, END

from src.llm import llm


# 1. Define shared state
class AgentState(TypedDict):
    question: str
    intent: str
    answer: str


# 2. Router node
def router_node(state: AgentState):

    question = state["question"].lower()

    if any(word in question for word in ["order", "tracking", "shipment", "delivery"]):
        intent = "order_support"
    else:
        intent = "faq"

    return {"intent": intent}


# 3. Routing function
def route_request(state: AgentState) -> Literal["order_support", "faq"]:
    return state["intent"]


# 4. Order support agent node
def order_support_node(state: AgentState):

    prompt = f"""
    You are a customer order support assistant.

    Help customers with order-related questions.
    Do not invent order details.
    If an order ID or database information is needed, ask the customer for it.

    Customer question: {state["question"]}
    """

    response = llm.invoke(prompt)

    return {"answer": response.content}


# 5. FAQ agent node
def faq_node(state: AgentState):

    prompt = f"""
    You are a customer service FAQ assistant.

    Answer customer questions clearly and professionally.
    Do not invent company-specific policies.

    Customer question: {state["question"]}
    """

    response = llm.invoke(prompt)

    return {"answer": response.content}


# 6. Build graph
builder = StateGraph(AgentState)

builder.add_node("router", router_node)
builder.add_node("order_support", order_support_node)
builder.add_node("faq", faq_node)

# 7. Define execution flow
builder.add_edge(START, "router")

builder.add_conditional_edges(
    "router",
    route_request,
    {
        "order_support": "order_support",
        "faq": "faq"
    }
)

builder.add_edge("order_support", END)
builder.add_edge("faq", END)

# 8. Compile
graph = builder.compile()
