from typing import TypedDict
from langgraph.graph import StateGraph, END

from agents.router_agent import router_agent
from agents.billing_agent import billing_agent
from agents.technical_agent import technical_agent
from agents.escalation_agent import escalation_agent


class AgentState(TypedDict):
    query: str
    category: str
    response: str


def router_node(state: AgentState):
    category = router_agent(state["query"]).strip()
    state["category"] = category
    return state


def billing_node(state: AgentState):
    state["response"] = billing_agent(state["query"])
    return state


def technical_node(state: AgentState):
    state["response"] = technical_agent(state["query"])
    return state


def escalation_node(state: AgentState):
    state["response"] = escalation_agent(state["query"])
    return state


graph = StateGraph(AgentState)

graph.add_node("router", router_node)
graph.add_node("billing", billing_node)
graph.add_node("technical", technical_node)
graph.add_node("escalation", escalation_node)

graph.set_entry_point("router")


def route(state: AgentState):
    category = state["category"].lower()

    if "billing" in category:
        return "billing"
    elif "technical" in category:
        return "technical"
    else:
        return "escalation"


graph.add_conditional_edges(
    "router",
    route,
    {
        "billing": "billing",
        "technical": "technical",
        "escalation": "escalation",
    },
)

graph.add_edge("billing", END)
graph.add_edge("technical", END)
graph.add_edge("escalation", END)

app_graph = graph.compile()