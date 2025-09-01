from google.adk import Runner
from google.adk.agents import Agent
from google.adk.sessions import InMemorySessionService
from google.genai import types

from tools import retrieve_movie_list_based_on_genre, retrieve_genre_list_with_their_ids


async def ask_agent(query: str, session: InMemorySessionService, runner):
    content = types.Content(role="user", parts=[types.Part(text=query)])
    async for event in runner.run_async(user_id="user1", session_id="sess1", new_message=content):
        if event.is_final_response():
            print(f"Agent > {event.content.parts[0].text}")


class MovieAgent:
    def __init__(self):
        self.agent = Agent(
            name="movie_agent",
            model="gemini-2.5-flash",  # You can replace this with your preferred model
            description="A simple agent that suggest movie recommendations based on their genres.",
            instruction="You are a helpful movie assistant. Greet the user and offer help in recommending movies",
            tools = [ retrieve_genre_list_with_their_ids, retrieve_movie_list_based_on_genre]
        )

    async def setup(self):
        session_service = InMemorySessionService()
        session = await session_service.create_session(app_name="movie_agent", user_id="user1", session_id="sess1")
        runner = Runner(agent=self.agent, app_name="movie_agent", session_service=session_service)
        return session, runner
