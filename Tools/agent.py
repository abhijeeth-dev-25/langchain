from dotenv import load_dotenv
load_dotenv()

import os
# pyrefly: ignore [untyped-import]
import requests
from rich import print

from langchain_mistralai import ChatMistralAI
from langchain.tools import tool
# pyrefly: ignore [missing-import]
from langchain_tavily import TavilySearch 
from langchain.agents import create_agent


# Weather tool

@tool
def get_weather(city: str) -> str:
    """Get current weather of a city."""

    api_key = os.getenv("OPENWEATHERMAP_API_KEY")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            weather = data["weather"][0]["description"]
            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            wind_speed = data["wind"]["speed"]

            return (
                f"Weather in {city}\n"
                f"Condition: {weather}\n"
                f"Temperature: {temp}°C\n"
                f"Feels Like: {feels_like}°C\n"
                f"Humidity: {humidity}%\n"
                f"Wind Speed: {wind_speed} m/s"
            )

        else:
            return f"Error {response.status_code}: {data.get('message')}"

    except Exception as e:
        return f"Error: {e}"


# Tavily News tool

tavily_tool = TavilySearch(max_results=3, topic="news")

@tool
def get_news(topic: str) -> str:
    """Get latest news about a topic or city."""

    try:
        results = tavily_tool.invoke(f"latest news in {topic}")
        if not results:
            return f"No news found for '{topic}'."

        news_lines = []
        for item in results:
            title = item.get("title", "No title")
            url = item.get("url", "")
            news_lines.append(f"- {title}\n  {url}")

        return "\n".join(news_lines)

    except Exception as e:
        return f"Error fetching news: {e}"


llm = ChatMistralAI(model="mistral-small-latest")

agent = create_agent(
    model=llm,
    tools=[get_weather, get_news],
    system_prompt="You are a helpful city advisor. You provide both latest news and weather conditions of the city."
)

print("Enter 'exit' to quit.")

while True:
    input_user = input("You: ")
    print()

    if input_user.lower() == "exit":
        break

    result = agent.invoke(
        {"messages": [{"role": "user", "content": input_user}]}
    )

    print("AI:", result['messages'][-1].content)
    print()

