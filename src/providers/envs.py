from dotenv import load_dotenv
import os
import logging

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "")
OLLAMA_EMBEDDINGS = os.getenv("OLLAMA_EMBEDDINGS", "")

NEO4J_URI = os.getenv("NEO4J_URI", "")
NEO4J_USER = os.getenv("NEO4J_USER", "")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "")

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

if not OLLAMA_MODEL or not OLLAMA_EMBEDDINGS:
    logging.warning(
        "OLLAMA_EMBEDDINGS or OLLAMA_MODEL environment variables are not set."
    )

if not NEO4J_URI or not NEO4J_USER or not NEO4J_PASSWORD:
    logging.warning(
        "NEO4J_URI, NEO4J_USER, or NEO4J_PASSWORD environment variables are not set. Neo4j connection will not be available."
    )
