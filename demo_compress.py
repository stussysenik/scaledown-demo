from client import post_json, save

payload = {
    "context": (
        "ScaleDown is a context engineering platform. It provides task-specific constrained decoding models. "
        "Compress removes redundant context before a downstream LLM call. Summarize produces abstractive summaries. "
        "Extract pulls schema-defined entities from text with confidence and offsets. Classify answers choice, yes/no, "
        "and score questions with calibrated probabilities. Toolcall returns one schema-valid tool call and never prose. "
        "The platform exposes OpenAI-compatible chat completions for summarize/extract/toolcall and separate endpoints for "
        "compress and decisions. Users include API keys via x-api-key header. Compression can be auto or a fixed rate."
    ),
    "prompt": "What does ScaleDown Compress do, and how is it different from Summarize?",
    "scaledown": {"rate": "auto"},
}
status, body = post_json('https://api.scaledown.ai/compress/raw/', payload)
save('compress.json', {'request': payload, 'status': status, 'response': body})
print(status)
