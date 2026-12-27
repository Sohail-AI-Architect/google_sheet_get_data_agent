import re
import requests
from decouple import config


def send_whatsapp_message_function(number, message, *, confirmed=False):
    approved = config("APPROVED_RECIPIENT", default="")
    if not confirmed or not re.fullmatch(r"\+[1-9][0-9]{7,14}", approved) or number != approved:
        raise PermissionError("Explicit approval and a matching recipient are required")
    instance = config("INSTANCE_ID")
    token = config("API_TOKEN")
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", instance) or not token or not message.strip():
        raise ValueError("Check delivery settings and message")
    try:
        result = requests.post(
            f"https://api.ultramsg.com/{instance}/messages/chat",
            data={"token": token, "to": approved, "body": message},
            timeout=15, allow_redirects=False,
        )
        if result.status_code == 200 and str(result.json().get("sent")).lower() == "true":
            return "Message accepted"
    except (requests.RequestException, ValueError):
        pass
    return "Delivery unconfirmed"
