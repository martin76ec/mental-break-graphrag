from rag.documents import (
    md_chunks_join,
    md_read,
    md_split,
    pdf_chunk_to_md,
    pdf_read,
    pdf_split,
)
import os

from langchain_neo4j import Neo4jGraph
from langchain_neo4j import Neo4jVector
from rag.embeddings import embeddings_get
from providers.envs import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD, OLLAMA_EMBEDDINGS
from rag.graphs import graph_get

from langchain_ollama import OllamaEmbeddings


def pdf_process_to_md(pdf_path: str):
    pdf = pdf_read(pdf_path)
    pdf_chunks = pdf_split(pdf)
    md_pseudo_chunks = [pdf_chunk_to_md(chunk) for chunk in pdf_chunks]

    filename = os.path.basename(pdf_path)
    md_path = md_chunks_join(md_pseudo_chunks, filename)

    md = md_read(md_path)
    return md_split(md)


def embeddings_save_neo4j(md_chunks, md_embeddings):
    """saves embeddings to neo4j"""
    ollama_embeddings = OllamaEmbeddings(model=OLLAMA_EMBEDDINGS)

    vectorstore = Neo4jVector.from_existing_index(
        embedding=ollama_embeddings,
        url=NEO4J_URI,
        username=NEO4J_USER,
        password=NEO4J_PASSWORD,
        index_name="embeddings",
        node_label="Document",
        embedding_node_property="embedding",
        text_node_property="text",
    )
    texts = [chunk.page_content for chunk in md_chunks]
    vectorstore.add_embeddings(texts=texts, embeddings=md_embeddings)


def graph_save_neo4j(k_graph):
    """saves knowledge graph to neo4j"""
    graph = Neo4jGraph(
        url=NEO4J_URI,
        username=NEO4J_USER,
        password=NEO4J_PASSWORD,
    )
    graph.add_graph_documents(k_graph)


def doc_to_graph_and_vec(pdf_path: str):
    md_chunks = pdf_process_to_md(pdf_path)

    # vectors
    md_embeddings = [embeddings_get(chunk) for chunk in md_chunks]
    embeddings_save_neo4j(md_chunks, md_embeddings)

    # knowledge graph
    graph = graph_get(md_chunks)
    graph_save_neo4j(graph)
