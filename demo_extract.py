from client import post_json, save, parse_chat_content

payload = {
    "model": "extract",
    "messages": [
        {"role": "system", "content": "Deduplicate entities. Prefer exact values from text."},
        {"role": "user", "content": (
            "On May 12, 2026, Acme Corp reported $4.2M ARR, up 18% year-over-year. "
            "CEO Maya Lin said the company will open a London office in Q4 2026. "
            "The support plan costs $99 per seat per month."
        )},
    ],
    "response_format": {
        "type": "json_schema",
        "json_schema": {
            "name": "company_update",
            "schema": {
                "type": "object",
                "properties": {
                    "company": {"type": "string", "description": "Company name"},
                    "metric": {"type": "string", "description": "Financial/business metric with value"},
                    "person": {"type": "string", "description": "Person named in text"},
                    "date_or_quarter": {"type": "string", "description": "Date or quarter mentioned"},
                    "sentiment": {
                        "type": "string",
                        "enum": ["positive", "neutral", "negative"],
                        "description": "Overall business sentiment"
                    }
                },
                "required": ["company", "metric", "person", "date_or_quarter", "sentiment"]
            }
        }
    }
}
status, body = post_json('https://api.scaledown.ai/v1/chat/completions', payload)
parsed = parse_chat_content(body)
save('extract.json', {'request': payload, 'status': status, 'parsed_content': parsed, 'response': body})
print(status)
