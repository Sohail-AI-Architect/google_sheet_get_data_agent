import requests
from my_config.config import INSTANCE_ID, API_TOKEN

def send_whatsapp_message_function(number: str, message: str) -> str:
    """Send WhatsApp message via UltraMSG API"""
    url = f"https://api.ultramsg.com/{INSTANCE_ID}/messages/chat"
    payload = {
        "token": API_TOKEN,
        "to": number,
        "body": message
    }

    print("📞 WhatsApp tool triggered")
    print("🔗 URL:", url)
    print("📤 Number:", number)
    print("📦 Message:", message[:100] + "..." if len(message) > 100 else message)

    try:
        response = requests.post(url, data=payload)
        if response.status_code == 200:
            return f"✅ Message sent successfully to {number}"
        else:
            return f"❌ Failed to send message. Status: {response.status_code}, Error: {response.text}"
    except Exception as e:
        return f"❌ Exception occurred while sending message: {str(e)}"
