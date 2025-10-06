from fetch_user_data.user_data import fetch_user_data_function
from whatsapp import send_whatsapp_message_function
from agents import set_tracing_disabled
import rich
import re

set_tracing_disabled(disabled=True)

# 📱 Sohail's WhatsApp number
SOHAIL_WHATSAPP_NUMBER = "+923343586725"

# 📦 Extract WhatsApp number from input (if any)
def extract_number(text: str) -> str | None:
    match = re.search(r"\+923\d{9}\b", text)
    return match.group(0) if match else None

# 📦 Format user data for WhatsApp
def format_user_data(data: list) -> str:
    if not data:
        return "Koi user data nahi mila."
    return "\n\n".join([
        f"👤 *{user['name']}*\n📧 {user['email']}\n📞 {user['phone']}\n🌐 {user['website']}"
        for user in data
    ])

# 🧠 Rishty Wali Agent Logic
def rishty_agent_logic(input_text: str) -> str:
    rich.print("[bold yellow]🔍 Fetching user data...[/bold yellow]")
    try:
        user_data = fetch_user_data_function()
        if not user_data:
            return "⚠️ Koi user data nahi mila Google Sheet se."
        rich.print(f"✅ Total users fetched: {len(user_data)}")
    except Exception as e:
        return f"❌ Data fetch failed: {e}"

    number = extract_number(input_text) or SOHAIL_WHATSAPP_NUMBER
    rich.print(f"📱 Using WhatsApp number: [bold green]{number}[/bold green]")

    message = format_user_data(user_data)
    if not message.strip():
        return "⚠️ Message body khaali hai. Pehle batao kya bhejna hai, phir bhejti hoon."

    rich.print("[bold cyan]📤 Preparing to send WhatsApp message...[/bold cyan]")
    rich.print(f"[italic]📦 Message Preview:[/italic]\n{message}")

    try:
        result = send_whatsapp_message_function(number, message)
        rich.print(f"✅ WhatsApp response:\n{result}")
        return result
    except Exception as e:
        rich.print(f"[bold red]❌ WhatsApp send failed:[/bold red] {e}")
        fallback = (
            "Maaf kijiye beta, WhatsApp par data bhejne mein kuch takleef ho rahi hai. "
            "Mujhe takneeki masla ho gaya hai. Yeh raha aapka data yahan:\n\n" + message
        )
        return fallback

# 🧪 Run the logic directly
user_input = "User ka sara data WhatsApp par bhej do."
final_output = rishty_agent_logic(user_input)

# 🖨 Final output
rich.print("[bold magenta]🎉 Final Output:[/bold magenta]")
rich.print(final_output)
