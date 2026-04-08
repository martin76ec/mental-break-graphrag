from typing import TypedDict, Annotated, List
import json
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from agents.doc_agent import doc_agent_run
from agents.qa_agent import qa_agent_run
from agents.spv_agent import spv_agent_run

# 1. Define the graph state
class AgentState(TypedDict):
    question: str
    doc_agent_response: dict
    qa_agent_response: str
    spv_agent_response: str
    retries: int

# 2. Define the nodes
def doc_agent_node(state: AgentState) -> dict:
    """
    Node for the document agent.
    """
    print("--- Running doc_agent_node ---")
    print(f"State: {state}")
    doc_agent_result = doc_agent_run(state["question"])
    print(f"doc_agent_result: {doc_agent_result}")
    return {"doc_agent_response": doc_agent_result}

def qa_agent_node(state: AgentState) -> dict:
    """
    Node for the QA agent.
    """
    print("--- Running qa_agent_node ---")
    print(f"State: {state}")
    qa_agent_output = qa_agent_run(state["question"], state["doc_agent_response"])
    print(f"qa_agent_output: {qa_agent_output}")
    return {"qa_agent_response": qa_agent_output}

def spv_agent_node(state: AgentState) -> dict:
    """
    Node for the supervisor agent.
    """
    print("--- Running spv_agent_node ---")
    print(f"State: {state}")
    spv_agent_output = spv_agent_run(state["qa_agent_response"])
    print(f"spv_agent_output: {spv_agent_output}")
    return {"spv_agent_response": spv_agent_output}

# 3. Define the edges
def should_continue(state: AgentState) -> str:
    """
    Determines the next step based on the QA agent's response.
    """
    try:
        qa_eval = json.loads(state["qa_agent_response"])
        if qa_eval.get("evaluation") == "Pass":
            return "end"
        elif qa_eval.get("action") == "Retry" and state.get("retries", 0) < 3:
            return "doc_agent"
        else:
            return "spv_agent"
    except (json.JSONDecodeError, KeyError):
        return "spv_agent"

# 4. Build the graph
graph_builder = StateGraph(AgentState)

# Add the nodes to the graph
graph_builder.add_node("doc_agent", doc_agent_node)
graph_builder.add_node("qa_agent", qa_agent_node)
graph_builder.add_node("spv_agent", spv_agent_node)


# Set the entry point and connect nodes
graph_builder.add_edge(START, "doc_agent")
graph_builder.add_edge("doc_agent", "qa_agent")
graph_builder.add_conditional_edges(
    "qa_agent",
    should_continue,
    {
        "end": END,
        "doc_agent": "doc_agent",
        "spv_agent": "spv_agent",
    },
)
graph_builder.add_edge("spv_agent", END)


# Compile the graph
app = graph_builder.compile()

# Function to run the graph
def run_graph(question: str):
    """
    Runs the agent graph with the given question.
    """
    print("--- Running graph ---")
    initial_state = {"question": question, "retries": 0}
    print(f"Initial state: {initial_state}")
    final_state = app.invoke(initial_state)
    print(f"Final state: {final_state}")
    
    # Extract the final answer
    try:
        qa_eval = json.loads(final_state.get("qa_agent_response", "{}"))
        if qa_eval.get("evaluation") == "Pass":
            return qa_eval.get("answer")
    except json.JSONDecodeError:
        pass

    return final_state.get("spv_agent_response", "I apologize, but I was unable to process your request.")
