from datetime import datetime
def get_time_date():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S");

Tools = [
    {
    "type":"function",
    "function":{
        "name":"get_time_date",
        "description":"return the current date and time as a formatted string",
        "parameters":{}
    }
    },
]


function_name_to_function_map={
    "get_time_date":get_time_date
}