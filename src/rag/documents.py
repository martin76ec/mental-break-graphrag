from pypdf import PdfReader
import os

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.prompts import ChatPromptTemplate
from langchain_classic.globals import set_llm_cache
from langchain_community.cache import SQLiteCache
from providers.envs import OLLAMA_MODEL
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

set_llm_cache(SQLiteCache(database_path=".langchain.db"))


def pdf_read(path: str):
    """read pdf file"""
    reader = PdfReader(path)
    return reader


def pdf_split(pdf):
    """split pdf into chunks"""
    return [p.extract_text() for p in pdf.pages]


def pdf_chunk_to_md(chunk):
    """uses ollama model to translate from pdf to"""
    # Uses an sqlite langachain cache

    chat_model = ChatOllama(model=OLLAMA_MODEL)

    template = """
    You are a document converter. You will be given a chunk of a PDF file and you need to convert it to a markdown file.
    The markdown file should be easy to read and should not contain any images or other non-text elements.
    Keep the original language of the document.
    
    This is the chunk you need to convert:
    {chunk}
    """

    prompt = ChatPromptTemplate.from_template(template)

    chain = prompt | chat_model | StrOutputParser()

    return chain.invoke({"chunk": chunk})


def md_chunks_join(md_chunks, filename) -> str:
    """write md chunks to .markdown/filename and return the path"""
    markdown_dir = ".markdown"
    os.makedirs(markdown_dir, exist_ok=True)
    file_path = os.path.join(markdown_dir, f"{filename}.md")
    with open(file_path, "w") as f:
        for chunk in md_chunks:
            f.write(chunk + "\n\n")
    return file_path


def md_read(path: str):
    """read md file"""
    loader = TextLoader(path)
    return loader.load()


def md_split(md):
    """split pdf into chunks"""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, chunk_overlap=200, add_start_index=True
    )
    all_splits = text_splitter.split_documents(md)
    return all_splits
