from use_cases.doc_to_graph_and_vec import doc_to_graph_and_vec
from use_cases.ask_to_agent import ask
import os
import glob


def docs_process():
    """read docs from data data folder and pass it to the doc use case, if they are already processed skip"""
    data_dir = "data"
    pdf_files = glob.glob(os.path.join(data_dir, "*.pdf"))

    for file_path in pdf_files:
        print(f"Processing {file_path}...")
        doc_to_graph_and_vec(file_path)


def main():
    """process a message message about the docs"""
    msg = "Qué sucede si encuentro a un estudiante fumando en el campus?" # Example message
    answer = ask(msg)
    print(f"Answer: {answer}")


# docs_process()
main()
