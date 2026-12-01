from types import SimpleNamespace
from Utilities.utilities import log
from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import TOOLS, run_tool

load_dotenv()  # by default looks for .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = []

# safety limit: the max number of model rounds for one user question
MAX_STEPS = 5

messages.append({
    "role": "system",
    "content": (
        "You are a helpful, humble assistant for Zorvex Technologies employees. "
        "Answer general questions (programming, science, advice) from your own knowledge. "
        "Use get_current_time, get_city_weather and get_user_city only for the current time, the weather, or the user's city. "
        "For ANY question about Zorvex policies, benefits, leave, medical cover, HR, hiring, tech processes, incident reports or travel expenses, "
        "you MUST first call search_knowledge_base. "
        "Answer company questions ONLY from the text that search_knowledge_base returns. Do not use outside knowledge for company facts. "
        "After the answer, cite the source like (leave_policy.txt #3). "
        "If the returned text does not contain the answer, say exactly: I could not find this in the knowledge base. "
        "Keep answers under 100 words."
    ),
})


def handle_content(delta, state):
    # print and collect the text part of the streamed chunk
    if not delta.content:
        return

    if not state["label_printed"]:
        print("Assistant: ", end="", flush=True)
        state["label_printed"] = True

    print(delta.content, end="", flush=True)
    state["full_response"] += delta.content


def handle_tool_calls(delta, calls):
    # collect the tool call pieces that arrive across multiple chunks
    for tc in (delta.tool_calls or []):
        obj = calls.setdefault(
            tc.index,
            SimpleNamespace(
                id=None,
                function=SimpleNamespace(name="", arguments=""),
            ),
        )

        if tc.id:
            obj.id = tc.id

        if tc.function and tc.function.name:
            obj.function.name = tc.function.name

        if tc.function and tc.function.arguments:
            obj.function.arguments += tc.function.arguments


def stream_chat(history):
    stream = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=history,
        tools=TOOLS,
        stream=True,
    )

    state = {"full_response": "", "label_printed": False}
    calls = {}

    # streaming started
    try:
        for chunk in stream:
            if not chunk.choices:
                continue

            delta = chunk.choices[0].delta
            handle_content(delta, state)
            handle_tool_calls(delta, calls)

    except KeyboardInterrupt:
        print("\nStopped by you")
        calls = {}

    if state["label_printed"]:
        print()  # move to the next line after the assistant response

    calls_list = [calls[key] for key in sorted(calls)]

    return state["full_response"], calls_list


def build_tool_call_payload(tool_calls):
    # it converts our collected tool calls into the dict format that the API expects inside an assistant message
    payload = []

    for tool_call in tool_calls:
        tool_call_dict = {
            "id": tool_call.id,
            "type": "function",
            "function": {
                "name": tool_call.function.name,
                "arguments": tool_call.function.arguments,
            },
        }

        payload.append(tool_call_dict)

    return payload


while True:
    try:
        user_input = input("\nUser:")
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
        break

    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # chained tool calling
    for step in range(MAX_STEPS):
        full_response, tool_calls = stream_chat(messages)

        if not tool_calls:
            # final answer: save it in history so the model remembers it
            messages.append({
                "role": "assistant",
                "content": full_response
            })
            break

        log(f"Step {step + 1}: model requested {len(tool_calls)}")

        messages.append({
            "role": "assistant",
            "content": full_response,
            "tool_calls": build_tool_call_payload(tool_calls)
        })

        for tool_call in tool_calls:
            result = run_tool(tool_call)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result),
            })

    else:
        # in python else after a for loop runs only if the loop finishes normally,
        # means it was not ended by a break
        # we ran out of steps and the model cannot give the final answer
        fallback = "sorry, I could not finish this within the step limit"

        messages.append({
            "role": "assistant",
            "content": fallback
        })

        print("Assistant: " + fallback)