from agents.graph_agent import run_graph

def ask(question: str):
    """
    Sends questions to a langgraph agent graph.
    The graph will orchestrate the agents to answer the question.
    """
    return run_graph(question)

