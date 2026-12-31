from langgraph.graph import END, START, StateGraph

from graph.router import route_question
from nodes.answer_node import generate_answer
from nodes.api_node import api_node
from nodes.classifier import classify_question
from nodes.database_node import database_node
from nodes.general_node import general_node
from nodes.rag_node import rag_node
from state.chat_state import ChatState


def build_graph():
    builder = StateGraph(ChatState)

    builder.add_node("classify", classify_question)
    builder.add_node("database", database_node)
    builder.add_node("rag", rag_node)
    builder.add_node("api", api_node)
    builder.add_node("general", general_node)
    builder.add_node("answer", generate_answer)

    builder.add_edge(START, "classify")
    builder.add_conditional_edges(
        "classify",
        route_question,
        {
            "database": "database",
            "rag": "rag",
            "api": "api",
            "general": "general",
        },
    )
    builder.add_edge("database", "answer")
    builder.add_edge("rag", "answer")
    builder.add_edge("api", "answer")
    builder.add_edge("general", "answer")
    builder.add_edge("answer", END)

    return builder.compile()
# create object of builder_graph()
graph = build_graph()