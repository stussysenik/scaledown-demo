from client import post_json, save

payload = {
    "model": "classify-1",
    "state": {"text": "I was charged twice for my subscription and want a refund, or I will cancel."},
    "questions": {
        "category": {
            "type": "choice",
            "instructions": "Pick the single best category.",
            "criteria": {
                "billing": "Charge, invoice, refund, or payment problem.",
                "technical": "Bug, outage, or feature not working.",
                "account": "Login, access, or settings."
            }
        },
        "is_churn_risk": {
            "type": "noul",
            "instructions": "Does the text signal cancellation/churn risk?"
        },
        "urgency": {
            "type": "score",
            "instructions": "How urgent is this for support?",
            "criteria": ["Low: informational", "Medium: needs timely response", "High: immediate attention needed"]
        }
    }
}
status, body = post_json('https://api.scaledown.ai/v1/scaledown', payload)
save('classify.json', {'request': payload, 'status': status, 'response': body})
print(status)
