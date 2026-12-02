from client import post_json, save

payload = {
    "model": "toolcall",
    "messages": [
        {"role": "system", "content": "Pick the best tool. Extract arguments from user text."},
        {"role": "user", "content": "Book Le Petit Bistro for 2 people tonight at 8pm."}
    ],
    "tools": [
        {
            "type": "function",
            "function": {
                "name": "book_restaurant",
                "description": "Book a restaurant table. time format HH:MM 24h.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "restaurant": {"type": "string", "description": "Restaurant name"},
                        "party_size": {"type": "integer", "description": "Number of people"},
                        "time": {"type": "string", "description": "Reservation time, HH:MM 24h"}
                    },
                    "required": ["restaurant", "party_size", "time"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Get weather for a city.",
                "parameters": {
                    "type": "object",
                    "properties": {"city": {"type": "string"}},
                    "required": ["city"]
                }
            }
        }
    ],
    "tool_choice": "auto"
}
status, body = post_json('https://api.scaledown.ai/v1/chat/completions', payload)
tool_call = None
try:
    tool_call = body['choices'][0]['message']['tool_calls'][0]
except Exception:
    pass
save('toolcall.json', {'request': payload, 'status': status, 'tool_call': tool_call, 'response': body})
print(status)
