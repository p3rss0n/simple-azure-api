from fastapi import FastAPI

app = FastAPI()

messages = []

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/messages")
def get_messages():
    return messages

@app.post("/api/messages")
def add_message(payload: dict):
    text = payload.get("text", "")
    message = {
        "id": len(messages) + 1,
        "text": text
    }
    messages.append(message)
    return message
