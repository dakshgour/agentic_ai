#standdard modules
import os
#3rd party modules
from datetime import datetime
from tavily import TavilyClient
import json
import requests
#local modules
from Utilities.Utilities import log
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

def get_weather_city(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    response.raise_for_status()
    return response.text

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
    },
    {
        "type":"function",
        "function":{
            "name":"get_weather_city",
            "description":"get the weather of the city asked by user",
            "parameters":{
                "type":"object",
                "properties": {
                    "city": {
                        "type":"string",
                        "description":"the city for which the user wants to find the weather"
                    }
                },
                "required":["city"]
            }
        }
    }
]


function_name_to_function_map = {
    "get_time_date": get_time_date,
    "web_search": web_search,
    "user_city":user_city,
    "get_weather_city":get_weather_city
}

def run_tool(tool_call):
    function_name = tool_call.function.name
    function_args={}
    try:
        function_args=json.loads(tool_call.function.arguments or "{}")
        fnc = function_name_to_function_map[function_name]
        log(f"🔨{function_name}({function_args})")
        res = fnc(**function_args)
    except Exception as e:
        res=f"Error while running {function_name} : {e}"
    
    
    log(f"  ⤷{res}")
    return res