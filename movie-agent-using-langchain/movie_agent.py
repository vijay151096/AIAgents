import os

from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import GoogleGenerativeAI

from tools import retrieve_genre_list_with_their_ids, retrieve_movie_list_based_on_genre


class MovieAgent:
    def __init__(self):
        self.llm = GoogleGenerativeAI(api_key=os.getenv("GOOGLE_API_KEY"), model="gemini-2.5-flash")
        self.agent = initialize_agent(
            tools = [retrieve_genre_list_with_their_ids, retrieve_movie_list_based_on_genre],
            llm= self.llm,
            agent_type=AgentType.OPENAI_FUNCTIONS,
            verbose = True
        )
