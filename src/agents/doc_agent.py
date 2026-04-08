from langchain_neo4j.chains.graph_qa.cypher import GraphCypherQAChain
from langchain_neo4j import Neo4jGraph
from langchain_ollama import ChatOllama
from providers.envs import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD, OLLAMA_MODEL


def doc_agent_run(question: str):
    """
    Performs a search into Neo4j using only graph capabilities.
    """
    print("--- Starting doc_agent_run ---")
    print(f"Question: {question}")

    # Initialize Neo4jGraph for graph-based QA
    graph = Neo4jGraph(
        url=NEO4J_URI,
        username=NEO4J_USER,
        password=NEO4J_PASSWORD,
    )


    # Initialize LLM
    llm = ChatOllama(model=OLLAMA_MODEL)

    # Create a GraphCypherQAChain
    chain = GraphCypherQAChain.from_llm(
        llm=llm,
        graph=graph,
        verbose=True,
        allow_dangerous_requests=True,
    )

    # Run the chain with the user's question
    response = chain.run(question)

    print("--- Response ---")
    print(response)
    print("--- Ending doc_agent_run ---")
    return response
