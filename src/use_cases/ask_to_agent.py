def ask(question: str):
    """
    sends questions to 3 agents:
     the first one is doc agent who makes an hybrid search into neo4j
     the second is qa agent who checks that the information comes from out graph and vectors and is only related to the information inside (about usfq), if not is should tell the user that the prompt should about usfq. It also should check if the model is hallacuinating or introduced something not related, it that happens it should retry the doc agent asking for a fix. Also it should check that the answer is short and easy to read, if not return to the doc agent.
     the third is supervisor agent, it should check if the answer is possitive or the agents failed, if failed it should write a registry of the failure to failures.md, in case doc and qa agent failed the supervisor should apologize the user.
    """
    answer = ""
    return answer
