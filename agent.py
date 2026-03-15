from datetime import datetime
import json
import requests
import re

API_KEY = "850d539d3bmshd641757ffc7a5e4p141a1ejsn3bad9699126b"
API_HOST = "indian-railway-irctc.p.rapidapi.com"

conversation_history = []
last_train_number = None

def call_ollama(prompt):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)
    return response.json()["response"]

def get_train_status(train_number):
    today = datetime.now().strftime("%Y%m%d")

    url = f"https://{API_HOST}/api/trains/v1/train/status"

    querystring = {
        "departure_date": today,
        "isH5": "true",
        "client": "web",
        "deviceIdentifier": "Mozilla Firefox-138.0.0.0",
        "train_number": train_number
    }

    headers = {
        "Content-Type": "application/json",
        "x-rapidapi-host": API_HOST,
        "x-rapidapi-key": API_KEY
    }

    response = requests.get(url, headers=headers, params=querystring)

    if response.status_code != 200:
        return {"error": "Unable to fetch train status."}

    data = response.json()
    body = data.get("body", {})

    stations = body.get("stations", [])
    current_station_code = body.get("current_station")

    next_station_name = "Unknown"

    for i, station in enumerate(stations):
        if station.get("stationCode") == current_station_code:
            if i + 1 < len(stations):
                next_station_name = stations[i + 1].get("stationName")
            break

    return {
        "train_number": train_number,
        "status": body.get("train_status_message", "Unknown"),
        "current_station": body.get("current_station", "Unknown"),
        "next_station": next_station_name,
        "last_updated": body.get("time_of_availability", "Unknown")
    }

def extract_train_number(text):
    match = re.search(r"\b\d{5}\b", text)
    if match:
        return match.group()
    return None

def ai_extract_train_number(user_input):
    global last_train_number

    history_text = "\n".join(conversation_history[-5:])

    prompt = f"""
You are an assistant helping with Indian train tracking.

Conversation so far:
{history_text}

If the user is asking about a train and mentions a 5-digit train number,
extract it.

If the user does NOT mention a train number but is referring to the previous train,
use the previous train number: {last_train_number}

Return ONLY valid JSON like:

{{ "train_number": "12345" }}

If no train number is relevant, return:

{{ "train_number": null }}

User message:
{user_input}
"""

    response = call_ollama(prompt)

    try:
        parsed = json.loads(response)
        train_number = parsed.get("train_number")

        if train_number:
            last_train_number = train_number

        return train_number

    except:
        return None
    
def train_agent(user_input):
    train_number = extract_train_number(user_input)

    if not train_number:
        return "Please provide a valid 5-digit train number."

    data = get_train_status(train_number)

    return (
        f"Train {data['train_number']} is currently {data['status']}.\n"
        f"Current station: {data['current_station']}\n"
        f"Next station: {data['next_station']}"
    )

def train_agent(user_input):
    global conversation_history

    conversation_history.append(f"User: {user_input}")

    train_number = ai_extract_train_number(user_input)

    if not train_number:
        reply = "Please provide a valid 5-digit train number."
        conversation_history.append(f"Assistant: {reply}")
        return reply

    result = get_train_status(train_number)

    if "error" in result:
        reply = result["error"]
        conversation_history.append(f"Assistant: {reply}")
        return reply

    reply = (
        f"Train {result['train_number']} status:\n"
        f"{result['status']}\n"
        f"Current station: {result['current_station']}\n"
        f"Next station: {result['next_station']}"
    )

    conversation_history.append(f"Assistant: {reply}")

    return reply

if __name__ == "__main__":
    print("Train AI Agent started. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break

        try:
            response = train_agent(user_input)
            print(f"Bot: {response}\n")
        except Exception as e:
            print(f"Bot: Something went wrong: {e}\n")