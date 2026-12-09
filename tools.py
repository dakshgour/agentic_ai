
from datetime import datetime
from tavily import TavilyClient
import os

# Initialize Tavily
tavily = TavilyClient(api_key=os.getenv("tvly-2BVIyQ-GMRjGyLbnP0UUGFz1VbcACPWtLhzDel7tZAGW5iSQ9"))


def get_time_date():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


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
    }
]


function_name_to_function_map = {
    "get_time_date": get_time_date,
    "web_search": web_search
}
