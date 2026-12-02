import json, os, pathlib, requests

ROOT = pathlib.Path(__file__).resolve().parent
KEY_PATH = pathlib.Path.home() / '.secrets' / 'scaledown-key'

def api_key():
    key = os.getenv('SCALEDOWN_API_KEY')
    if not key and KEY_PATH.exists():
        key = KEY_PATH.read_text().strip()
    if not key:
        raise SystemExit('Missing SCALEDOWN_API_KEY or ~/.secrets/scaledown-key')
    return key

def headers(json_content=True):
    h = {'x-api-key': api_key()}
    if json_content:
        h['Content-Type'] = 'application/json'
    return h

def post_json(url, payload, timeout=120):
    r = requests.post(url, headers=headers(), json=payload, timeout=timeout)
    try:
        body = r.json()
    except Exception:
        body = {'raw_text': r.text}
    return r.status_code, body

def save(name, data):
    out = ROOT / 'outputs' / name
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    return str(out)

def parse_chat_content(body):
    try:
        content = body['choices'][0]['message']['content']
        if isinstance(content, str):
            try:
                return json.loads(content)
            except Exception:
                return content
        return content
    except Exception:
        return None
