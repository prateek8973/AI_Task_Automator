from langgraph.graph import StateGraph, END
from typing import TypedDict
from tasks import route_task

class State(TypedDict):
    input: str
    output: str

# Controller node
def controller(state: State):
    user_input = state.get("input", "")
    if not user_input:
        state["output"] = "Error: No input provided!"
    else:
        try:
            state["output"] = route_task(user_input)
        except Exception as e:
            state["output"] = f"Error processing task: {str(e)}"
    return state

# Build workflow
graph = StateGraph(State)
graph.add_node("controller", controller)
graph.set_entry_point("controller")
graph.add_edge("controller", END)  # ✅ Use END instead of set_finish_point
workflow = graph.compile()

def run_ai_task(user_input: str):
    try:
        result = workflow.invoke({"input": user_input})
        if result is None:
            return "Error: Workflow did not return a result!"
        return result.get("output", "Error: Output missing!")
    except Exception as e:
        return f"Error running workflow: {str(e)}"

if __name__ == "__main__":
    print("\n===== AI Task Automator =====\n")
    query = input("Enter your instruction: ").strip()
    output = run_ai_task(query)
    print("\n===== RESULT =====\n")
    print(output)