"""Learn conditional routing by doubling a positive integer."""

from typing import Literal, TypedDict

from langgraph.graph import END, StateGraph


class State(TypedDict):
    number: int


def double(state: State) -> State:
    number = state["number"]
    if type(number) is not int or number <= 0:
        raise ValueError("Start with a positive integer.")
    return {"number": number * 2}


def decision(state: State) -> Literal["double", "finish"]:
    return "double" if state["number"] < 100 else "finish"


def finish(state: State) -> State:
    return {"number": state["number"]}


builder = StateGraph(State)
builder.add_node("double", double)
builder.add_node("finish", finish)
builder.set_entry_point("double")
builder.add_conditional_edges("double", decision, {"double": "double", "finish": "finish"})
builder.add_edge("finish", END)
graph = builder.compile()


if __name__ == "__main__":
    for update in graph.stream({"number": 1}, stream_mode="updates"):
        for node, state in update.items():
            print(node, state["number"])
