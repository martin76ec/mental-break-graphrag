from use_cases.doc_to_graph_and_vec import doc_to_graph_and_vec
from use_cases.ask_to_agent import ask


def docs_process():
    """read docs from data data folder and pass it to the doc use case, if they are already processed skip"""
    files = []

    for file in files:
        doc_to_graph_and_vec(file)


def main():
    """process a message message about the docs"""
    msg = ""
    ask(msg)


docs_process()
main()
