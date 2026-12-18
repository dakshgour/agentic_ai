from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import Tools,function_name_to_function_map,run_tool
import json
from Utilities.Utilities import log

load_dotenv()
client = OpenAI(
    base_url=os.getenv("Base_url"),
    api_key=os.getenv("api_key")
)
messages=[]
max_steps=6
messages.append(
    {
        "role":"system",
        "content":"You are a humble assistant who answers in 50 words or less,You answer basic questions from your own knowledge and use tools only when neccesarily required"
        
    }
)
while True:
    user_resp=input("\n🙍🏻Daksh: ");
    if user_resp.lower() in ["bye","over","goodbye","exit","quit"]:
        break
    messages.append(
        {
            "role":"user",
            "content":user_resp
        }
    )
    for steps in range(max_steps):
        response = client.chat.completions.create(
            model=os.getenv("model"),
            messages=messages,
            tools=Tools
            )
        
        msg = response.choices[0].message
        if not msg.tool_calls:
            break;

        log(f" Step_count : {steps+1} and llm requested {len(msg.tool_calls)} tool calls")
        
        messages.append(msg)

        for tool_call in msg.tool_calls:
            res = run_tool(tool_call)
            messages.append({
                "role":"tool",
                "tool_call_id":tool_call.id,
                "content":str(res)
            }
            )

    else:
        fallback="Sorry , response couldnt be generated within the max steps"
        messages.append({
            "role":"assistant",
            "content":fallback
        })
        print("Assistant : " + fallback)
        continue



    messages.append({
        "role":"assistant",
        "content":msg.content           
    }) 

    print("🤖Assistant : " + (msg.content or " "))
  