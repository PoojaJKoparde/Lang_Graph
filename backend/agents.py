def immigration_agent(state):
    answer = "For visa information, submit passport and documents."
    state["answer"] = answer
    state["handled_by"] = "ImmigrationAgent"
    state["history"].append(f"Answer: {answer}")
    state["history"].append("Handled by: ImmigrationAgent")
    return state


def education_agent(state):
    answer = "Check universities and colleges based on your course."
    state["answer"] = answer
    state["handled_by"] = "EducationAgent"
    state["history"].append(f"Answer: {answer}")
    state["history"].append("Handled by: EducationAgent")
    return state


def jobs_agent(state):
    answer = "Use job portals or recruitment agencies."
    state["answer"] = answer
    state["handled_by"] = "JobsAgent"
    state["history"].append(f"Answer: {answer}")
    state["history"].append("Handled by: JobsAgent")
    return state


def general_agent(state):
    answer = "This is a general response."
    state["answer"] = answer
    state["handled_by"] = "GeneralAgent"
    state["history"].append(f"Answer: {answer}")
    state["history"].append("Handled by: GeneralAgent")
    return state
