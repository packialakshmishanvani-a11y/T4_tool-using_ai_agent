import json
import os
from datetime import date
from openai import OpenAI

client = OpenAI()


# A deliberately small, allow-listed tool set.
def count_words(text: str) -> dict:
    return {"word_count": len(text.split())}


def today_date() -> dict:
    return {"date": date.today().isoformat()}


TOOLS = {
    "count_words": count_words,
    "today_date": today_date,
}

TOOL_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "count_words",
            "description": "Count whitespace-separated words in supplied text.",
            "parameters": {
                "type": "object",
                "properties": {"text": {"type": "string"}},
                "required": ["text"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "today_date",
            "description": "Return today's date from the local system.",
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False,
            },
        },
    },
]


def run_agent(user_goal: str, max_steps: int = 4) -> str:
    messages = [
        {
            "role": "system",
            "content": (
                "You are a task assistant. Use available tools when useful. "
                "Never claim a tool ran unless its result is present. "
                "Do not perform external actions or access files."
            ),
        },
        {"role": "user", "content": user_goal},
    ]
    for _ in range(max_steps):
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=messages,
            tools=TOOL_SCHEMA,
            tool_choice="auto",
            temperature=0,
        )
        msg = response.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))
        if not msg.tool_calls:
            return msg.content or ""
        for call in msg.tool_calls:
            name = call.function.name
            if name not in TOOLS:
                result = {"error": "Tool is not allow-listed"}
            else:
                try:
                    args = json.loads(call.function.arguments or "{}")
                    result = TOOLS[name](**args)
                except Exception as exc:
                    result = {"error": str(exc)}
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(result),
                }
            )
    return "Stopped: maximum tool steps reached. Please narrow the request."


if __name__ == "__main__":
    goal = input("Describe a task: ")
    print(run_agent(goal))
