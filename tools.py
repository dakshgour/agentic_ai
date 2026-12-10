
from datetime import datetime
from tavily import TavilyClient
import os

# Initialize Tavily
tavily = TavilyClient(api_key=os.getenv("web_search_api"))


def get_time_date():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def user_city():
    return "Chandigarh,India"


def web_search(query):
    response = tavily.search(
        query=query,
        max_results=5
    )

    results = []

    for result in response["results"]:
        results.append({
            "title": result["title"],
            "url": result["url"],
            "content": result["content"]
        })

    return str(results)


Tools = [
    {
        "type": "function",
        "function": {
            "name": "get_time_date",
            "description": "Return the current date and time",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the internet for current information, news, facts or topics that require web research",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query to look up on the internet"
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"user_city",
            "description":"tells the city where user lives.Basically whenever user mentions the city where he lives or where he stays"
        }
    }
]


function_name_to_function_map = {
    "get_time_date": get_time_date,
    "web_search": web_search,
    "user_city":user_city
}
