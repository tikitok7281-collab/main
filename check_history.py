import httpx
import json

TOKEN = "8422981242:AAE0R6dt07RkG-dYR4QPEpWtHoCV4qP9YQU"
ADMIN_ID = 8325037674
API = f"https://api.telegram.org/bot{TOKEN}"

# Try to get chat history with admin
r = httpx.get(f"{API}/getHistory", params={
    "chat_id": ADMIN_ID,
    "limit": 100
}, timeout=15)
print(json.dumps(r.json(), ensure_ascii=False, indent=2))
