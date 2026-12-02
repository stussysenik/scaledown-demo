from client import post_json, save, parse_chat_content

payload = {
    "model": "summarize",
    "messages": [
        {"role": "system", "content": "Use 3 short bullet points. Focus on what changed and why it matters."},
        {"role": "user", "content": (
            "Team update: We migrated support ticket triage from a general LLM prompt to ScaleDown Classify. "
            "The new flow labels tickets as billing, technical, or account, and flags churn risk with a yes/no question. "
            "After rollout, median routing latency dropped from 2.8s to 0.9s and token costs fell by 62%. "
            "The team also added Extract to pull product, plan, and requested refund amount into CRM fields. "
            "Next week they plan to evaluate Toolcall for agent routing."
        )},
    ],
}
status, body = post_json('https://api.scaledown.ai/v1/chat/completions', payload)
parsed = parse_chat_content(body)
save('summarize.json', {'request': payload, 'status': status, 'parsed_content': parsed, 'response': body})
print(status)
