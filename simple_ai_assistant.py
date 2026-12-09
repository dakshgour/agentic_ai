from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import Tools,function_name_to_function_map
import json
load_dotenv()
client = OpenAI(
    base_url=os.getenv("Base_url"),
    api_key=os.getenv("api_key")
)
messages=[]
messages.append(
    {
        "role":"system",
        "content":"You are a humble assistant who answers in 30 words or less"
    }
)
while True:
    user_resp=input("\nDaksh: ");
    if user_resp.lower() in ["bye","over","goodbye","exit","quit"]:
        break
    messages.append(
        {
            "role":"user",
            "content":user_resp
        }
    )
    response = client.chat.completions.create(
    model=os.getenv("model"),
    messages=messages,
    tools=Tools
    )

    msg = response.choices[0].message
    if msg.tool_calls:
        messages.append(msg)

        for tool_call in msg.tool_calls:
            function_name = tool_call.function.name
            function_args=json.loads(tool_call.function.arguments or "{}")

            fnc = function_name_to_function_map[function_name]
            res = fnc(**function_args)

            messages.append({
                "role":"tool",
                "tool_call_id":tool_call.id,
                "content":str(res)
            }
            )

        #2nd call to  llm api
        response = client.chat.completions.create(
            model=os.getenv("model"),
            messages=messages,
        )

        msg = response.choices[0].message

    messages.append({
        "role":"assistant",
        "content":msg.content
    }) 

    print("Assistant : " +msg.content)
  