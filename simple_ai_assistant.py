# standard library imports
import os
from types import SimpleNamespace

# Third-party imports
from openai import OpenAI
from dotenv import load_dotenv

# Local modules
from tools import TOOLS, run_tool
from Utilities.utilities import log
from memory import list_chats, load_chat, save_chat



load_dotenv() #by default looks for .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Safety limit: the max number of model rounds for ONE user question
MAX_STEPS = 5

# Repeated strings kept in one place (avoids duplicate-literal warnings)
ROLE_ASSISTANT = "assistant"
KEY_CONTENT = "content"
KEY_MESSAGES = "messages"

SYSTEM_MESSAGE = {
    "role": "system",
    KEY_CONTENT: (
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
}

messages = [SYSTEM_MESSAGE]
chat_file_path = None   # None means a new chat that is not saved yet


def handle_content(delta, state):
    #1. Content Streaming : Do we have message (content) from the LLM
    if not delta.content:
        return

    if not state["label_printed"]:
        print("🤖 Assistant: ", end="", flush=True)
        state["label_printed"] = True

    print(delta.content, end="", flush=True)
    state["full_response"] += delta.content


def handle_tool_calls(delta, calls):
    #2. Tool Calls
    for tc in (delta.tool_calls or []):
        obj = calls.setdefault(
            tc.index,
            SimpleNamespace(id=None, function=SimpleNamespace(name="", arguments="")),
        )
        if tc.id:
            obj.id = tc.id
        if tc.function and tc.function.name:
            obj.function.name += tc.function.name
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

    #Streaming started
    try:
        for chunk in stream:
            if not chunk.choices:
                continue

            delta = chunk.choices[0].delta
            handle_content(delta, state)
            handle_tool_calls(delta, calls)

    except KeyboardInterrupt:
        print("\n {Stopped By You}")
        calls = {}

    if state["label_printed"]:
        print()  # Move to the next line after the assistant's response

    calls_list = []
    for key in sorted(calls):
        calls_list.append(calls[key])

    return state["full_response"], calls_list


def build_tool_calls_payload(tool_calls):
    """
    Converts our collected tool calls into the dict format
    that the API expects inside an assistant message.
    """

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


# Print the saved chats as a numbered list
def show_chats(chats):
    chat_number = 1
    for chat in chats:
        title = chat["title"]
        count = chat["count"]
        updated = chat["updated"]

        print(f"{chat_number}. {title} - {count} messages (Last updated: {updated})")
        chat_number += 1

# Before starting the chat, offer the user to resume the last message
existing_chats = list_chats()

if existing_chats:
    last_chat = existing_chats[0]
    answer = input(f"Continue your last chat \"{last_chat['title']}\"? (y/n): ")

    if answer.strip().lower() == "y":
        data = load_chat(last_chat["path"])
        if data is not None:
            messages = [SYSTEM_MESSAGE] + data[KEY_MESSAGES]
            chat_file_path = last_chat["path"]
            print(f"Resumed: {last_chat['title']} ({len(data[KEY_MESSAGES])} messages)")


# Chat loop starts from here
while True:

    try:
        user_input = input("\n👦 ANANT: ")
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
        break

    if user_input.strip().lower() in ["exit", "quit", "bye", "goodbye"]:
        break

    # Now, user can also give commands like /new , /chats, /resume, /NEW, /CHATS, /RESUME

    command = user_input.strip().lower()

    if command == "/new":
        messages = [SYSTEM_MESSAGE]
        chat_file_path = None
        print("Started a new chat. The old one is still saved.")
        continue

    if command == "/chats":
        chats = list_chats()
        if chats:
            show_chats(chats)
        else:
            print("No saved chats yet.")
        continue

    if command == "/resume":
        chats = list_chats()
        if not chats:
            print("No chats to resume.")
            continue

        show_chats(chats)
        choice = input("Enter the Chat number to resume (Press Enter to cancel): ")
        choice = choice.strip()

        if not choice:
            continue

        if not choice.isdigit() or not (1 <= int(choice) <= len(chats)):
            print("Cancelled. Invalid Choice.")
            continue

        picked_chat = chats[int(choice) - 1]
        data = load_chat(picked_chat["path"])
        if data is None:
            print("That chat could not be loaded.")
            continue

        messages = [SYSTEM_MESSAGE] + data[KEY_MESSAGES]
        chat_file_path = picked_chat["path"]
        print(f"Resumed: {picked_chat['title']} ({len(data[KEY_MESSAGES])} messages)")
        continue

    messages.append(
        {
            "role": "user",
            KEY_CONTENT: user_input
        }
    )

    # Chained Tool Calling
    for step in range(MAX_STEPS):
        full_response, tool_calls = stream_chat(messages)

        if not tool_calls:
            break

        log(f"Step {step + 1}: model requested {len(tool_calls)} tool calls")

        messages.append({
            "role": ROLE_ASSISTANT,
            KEY_CONTENT: full_response,
            "tool_calls": build_tool_calls_payload(tool_calls)
        })

        for tool_call in tool_calls:
            result = run_tool(tool_call)
            messages.append({
                "role": "tool",
                "tool_call_id" : tool_call.id,
                KEY_CONTENT : str(result),
            })

    else:
        # Ran out of steps: The model never gave the final answer
        fallback = "Sorry, I could not finish this within the step limit."
        messages.append({
            "role": ROLE_ASSISTANT,
            KEY_CONTENT: fallback
        })
        print("🤖 Assistant: " + fallback)
        chat_file_path = save_chat(chat_file_path, messages[1:])
        continue

    messages.append({
            "role": ROLE_ASSISTANT,
            KEY_CONTENT: full_response
    })
    chat_file_path = save_chat(chat_file_path, messages[1:])