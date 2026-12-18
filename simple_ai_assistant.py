
from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import Tools, function_name_to_function_map, run_tool
import json
from Utilities.Utilities import log
from types import SimpleNamespace

load_dotenv()

client = OpenAI(
    base_url=os.getenv("Base_url"),
    api_key=os.getenv("api_key")
)

messages = []
max_steps = 6

messages.append(
    {
        "role": "system",
        "content": "You are a humble assistant who answers in 50 words or less, You answer basic questions from your own knowledge and use tools only when necessarily required"
    }
)


# STREAMING FUNCTION
def stream_chat(history):

    stream = client.chat.completions.create(
        model=os.getenv("model"),
        messages=history,
        tools=Tools,
        stream=True
    )

    full_response = ""
    calls = {}
    label_printed = False

    # Streaming started
    try:
        for chunk in stream:

            if not chunk.choices:
                continue

            delta = chunk.choices[0].delta

            # 1. Content Streaming
            if delta.content:

                if not label_printed:
                    print("🤖 Assistant: ", end="", flush=True)
                    label_printed = True

                print(delta.content, end="", flush=True)
                full_response += delta.content

            # 2. Tool Calls
            for tc in (delta.tool_calls or []):

                obj = calls.setdefault(
                    tc.index,
                    SimpleNamespace(
                        id=None,
                        function=SimpleNamespace(
                            name="",
                            arguments=""
                        )
                    )
                )

                if tc.id:
                    obj.id = tc.id

                if tc.function and tc.function.name:
                    obj.function.name += tc.function.name

                if tc.function and tc.function.arguments:
                    obj.function.arguments += tc.function.arguments

    except KeyboardInterrupt:
        print("\n {Stopped By You}")
        calls = {}

    if label_printed:
        print()

    calls_list = []

    for key in sorted(calls):
        calls_list.append(calls[key])

    return full_response, calls_list


# BUILD TOOL CALLS PAYLOAD
def build_tool_calls_payload(tool_calls):

    payload = []

    for tool_call in tool_calls:

        tool_call_dict = {
            "id": tool_call.id,
            "type": "function",
            "function": {
                "name": tool_call.function.name,
                "arguments": tool_call.function.arguments
            }
        }

        payload.append(tool_call_dict)

    return payload


# MAIN CHAT LOOP
while True:

    user_resp = input("\n 👱🏻 Daksh: ")

    if user_resp.lower() in ["bye", "over", "goodbye", "exit", "quit"]:
        break

    messages.append(
        {
            "role": "user",
            "content": user_resp
        }
    )

    # Chained Tool Calling
    for steps in range(max_steps):

        full_response, tool_calls = stream_chat(messages)

        if not tool_calls:
            break

        log(
            f" Step_count : {steps+1} and llm requested {len(tool_calls)} tool calls"
        )

        messages.append(
            {
                "role": "assistant",
                "content": full_response,
                "tool_calls": build_tool_calls_payload(tool_calls)
            }
        )

        for tool_call in tool_calls:

            res = run_tool(tool_call)

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(res)
                }
            )

    else:

        fallback = "Sorry, response couldn't be generated within the max steps"

        messages.append(
            {
                "role": "assistant",
                "content": fallback
            }
        )

        print("🤖 Assistant: " + fallback)
        continue

    messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )
