import os

bot_token = os.environ.get("BOT_TOKEN")
chat_id1 = os.environ.get("CHAT_ID1")
chat_id2 = os.environ.get("CHAT_ID2")

if not bot_token or not chat_id1 or not chat_id2:
    raise RuntimeError("Missing secrets: BOT_TOKEN, CHAT_ID1, CHAT_ID2")

with open("service.py", "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace("BOT_TOKEN_PLACEHOLDER", bot_token)
content = content.replace("CHAT_ID1_PLACEHOLDER", chat_id1)
content = content.replace("CHAT_ID2_PLACEHOLDER", chat_id2)

with open("service.py", "w", encoding="utf-8") as f:
    f.write(content)

print("Secrets injected successfully.")
