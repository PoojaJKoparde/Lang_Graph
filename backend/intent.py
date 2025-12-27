def detect_intent(state):
    text = state["question"].lower()

    if "study" in text or "college" in text or "university" in text:
        intent = "education"
    elif "job" in text or "work" in text:
        intent = "jobs"
    elif "visa" in text or "passport" in text:
        intent = "immigration"
    else:
        intent = "general"

    state["intent"] = intent
    state["history"].append(f"Detected intent: {intent}")
    return state
