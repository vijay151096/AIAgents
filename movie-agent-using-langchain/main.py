import asyncio
from movie_agent_graph import build_graph

async def main():
    graph = build_graph()
    print("🎬 Movie Agent running — type 'quit' to exit")

    while True:
        user_input = input("User > ")
        if user_input.lower() == "quit":
            break

        # Provide initial state with required "input" key
        result = await graph.ainvoke({"input": user_input})
        print("Agent >", result.get("input", "[No output]"))

if __name__ == "__main__":
    asyncio.run(main())
