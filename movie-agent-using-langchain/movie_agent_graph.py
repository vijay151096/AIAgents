import os
from langchain_google_genai import GoogleGenerativeAI
from langgraph.graph import StateGraph, END
from langchain_core.runnables import RunnableLambda
from tools import retrieve_genre_list_with_their_ids, retrieve_movie_list_based_on_genre

# Load LLM
llm = GoogleGenerativeAI(api_key=os.getenv("GOOGLE_API_KEY"), model="gemini-1.5-pro")

# Tool lookup
tools = {
    "retrieve_genre_list_with_their_ids": retrieve_genre_list_with_their_ids,
    "retrieve_movie_list_based_on_genre": retrieve_movie_list_based_on_genre
}


# Step 1: Call LLM
def run_llm(state: dict) -> dict:
    user_input = state.get("input", "")
    response = llm.invoke(user_input)
    # Pass output as next state input
    return {"input": response.content}


# Step 2: Call tool if LLM suggests one
def call_tool(state: dict) -> dict:
    message = state.get("input", "")

    # Simulated basic tool router based on keyword
    if "genre list" in message.lower():
        result = retrieve_genre_list_with_their_ids.invoke({})
        return {"input": str(result)}

    elif "movie list" in message.lower() or "genre id" in message.lower():
        result = retrieve_movie_list_based_on_genre.invoke({"genre_id": 28})
        return {"input": str(result)}

    return {"input": "No tool matched. Please ask about genres or movies."}


# LangGraph construction
def build_graph():
    builder = StateGraph(dict)

    builder.add_node("llm", RunnableLambda(run_llm))
    builder.add_node("tool", RunnableLambda(call_tool))

    builder.set_entry_point("llm")
    builder.add_edge("llm", "tool")
    builder.add_edge("tool", "llm")  # loop for multi-turn
    builder.add_edge("llm", END)  # option to end

    return builder.compile()
