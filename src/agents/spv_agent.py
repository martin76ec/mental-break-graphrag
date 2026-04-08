import json
from datetime import datetime


def spv_agent_run(qa_agent_output: str):
    """
    Supervises the QA process, logs failures, and provides a final answer or apology.
    """
    print("--- Starting spv_agent_run ---")
    print(f"qa_agent_output: {qa_agent_output}")

    try:
        qa_eval = json.loads(qa_agent_output)
    except json.JSONDecodeError:
        # If QA agent output is not valid JSON, it's a failure
        feedback = f"QA Agent output was not valid JSON: {qa_agent_output}"
        log_failure("JSON_PARSE_ERROR", feedback)
        return "I apologize, but there was an internal error processing your request."

    if qa_eval["evaluation"] == "Fail":
        if qa_eval["action"] == "Retry":
            # This action should ideally trigger a retry mechanism in the ask function
            # For now, we'll just log and suggest the revised question
            log_failure(
                "QA_FAIL_RETRY", qa_eval["feedback"], qa_eval["revised_question"]
            )
            response = f"I need to re-evaluate your question: {qa_eval['revised_question']}"
        elif qa_eval["action"] == "Refine":
            # This action should ideally trigger a refinement in the ask function
            log_failure("QA_FAIL_REFINE", qa_eval["feedback"])
            response = f"I need to refine the answer. Feedback: {qa_eval['feedback']}"
        else:  # Action is None, implying non-USFQ related question
            log_failure("QA_FAIL_NON_USFQ", qa_eval["feedback"])
            response = qa_eval["answer"]  # This should be "the prompt should about usfq"
    else:  # Evaluation is Pass
        response = qa_eval["answer"]
    
    print(f"spv_agent_run response: {response}")
    print("--- Ending spv_agent_run ---")
    return response


def log_failure(error_type: str, feedback: str, revised_question: str = None):
    """Logs failure details to failures.md"""
    print(f"--- Logging failure: {error_type} ---")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("failures.md", "a") as f:
        f.write(f"## Failure Log - {timestamp}\n")
        f.write(f"**Error Type:** {error_type}\n")
        f.write(f"**Feedback:** {feedback}\n")
        if revised_question:
            f.write(f"**Revised Question:** {revised_question}\n")
        f.write("---\n")
    print("--- Failure logged ---")

