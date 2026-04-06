from rag.documents import (
    md_chunks_join,
    md_read,
    md_split,
    pdf_chunk_to_md,
    pdf_read,
    pdf_split,
)
import os

from rag.embeddings import embeddings_get
from rag.graphs import graph_get


def pdf_process_to_md(pdf_path: str):
    pdf = pdf_read(pdf_path)
    pdf_chunks = pdf_split(pdf)
    md_pseudo_chunks = [pdf_chunk_to_md(chunk) for chunk in pdf_chunks]

    filename = os.path.basename(pdf_path)
    md_path = md_chunks_join(md_pseudo_chunks, filename)

    md = md_read(md_path)
    return md_split(md)


def embeddings_save_neo4j(md_embeddings):
    """saves embeddings to neo4j"""
    pass


def graph_save_neo4j(k_graph):
    """saves knowledge graph to neo4j"""
    pass


def doc_to_graph_and_vec(pdf_path: str):
    md_chunks = pdf_process_to_md(pdf_path)

    # vectors
    md_embeddings = [embeddings_get(chunk) for chunk in md_chunks]
    embeddings_save_neo4j(md_embeddings)

    # knowledge graph
    graph = graph_get(md_chunks)
    graph_save_neo4j(graph)
