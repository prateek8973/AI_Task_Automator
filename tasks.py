from agents import classify_intent, search_agent, summarizer_agent, note_agent

def route_task(user_input: str):
    intent = classify_intent(user_input)
    if intent == "search":
        return search_agent(user_input)
    elif intent == "summarize":
        return summarizer_agent(user_input)
    else:
        return note_agent(user_input)
