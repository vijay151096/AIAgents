import asyncio

from movie_agent import MovieAgent, ask_agent


async def main():
    input_query = "Start"
    agent = MovieAgent()
    session, runner = await agent.setup()
    while input_query != "quit":
        input_query = input("User > ")
        await ask_agent(input_query, session=session, runner=runner)


if __name__ == "__main__":
    asyncio.run(main())