"""OpenAI-backed ReAct loop for the Ducky Agents page."""

import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from services.agent_tools import TOOL_FUNCTIONS, TOOL_SCHEMAS


MAX_TOOL_ROUNDS = 8


def run_agent_turn(messages, on_tool_result=None, max_tool_rounds=MAX_TOOL_ROUNDS):
    """Append an assistant response to messages, executing LLM-selected tools as needed."""
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_API_MODEL")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set. Add it to the project's .env file.")
    if not model:
        raise RuntimeError("OPENAI_API_MODEL is not set in the environment.")

    client = OpenAI(api_key=api_key, base_url=os.getenv("OPENAI_API_BASE_URL"))

    for _ in range(max_tool_rounds):
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOL_SCHEMAS,
            tool_choice="auto",
        )
        message = response.choices[0].message
        calls = message.tool_calls or []
        if not calls:
            answer = message.content or "I completed the request, but the model returned no text."
            messages.append({"role": "assistant", "content": answer})
            return answer

        messages.append(
            {
                "role": "assistant",
                "content": message.content,
                "tool_calls": [
                    {
                        "id": call.id,
                        "type": "function",
                        "function": {
                            "name": call.function.name,
                            "arguments": call.function.arguments,
                        },
                    }
                    for call in calls
                ],
            }
        )

        for call in calls:
            tool_name = call.function.name
            try:
                arguments = json.loads(call.function.arguments or "{}")
                if not isinstance(arguments, dict):
                    raise ValueError("Tool arguments must be a JSON object.")
                tool = TOOL_FUNCTIONS.get(tool_name)
                if tool is None:
                    result = f"Unknown tool: {tool_name}"
                else:
                    result = tool(**arguments)
            except (json.JSONDecodeError, TypeError, ValueError) as exc:
                arguments = {}
                result = f"Invalid arguments for {tool_name}: {exc}"
            except Exception as exc:
                arguments = {}
                result = f"Tool execution error: {exc}"

            if on_tool_result is not None:
                on_tool_result(tool_name, arguments, result)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": str(result),
                }
            )

    answer = f"I stopped after {max_tool_rounds} rounds of tool calls to prevent an endless loop."
    messages.append({"role": "assistant", "content": answer})
    return answer
