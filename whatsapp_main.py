from fetch_user_data.user_data import fetch_user_data_function
from whatsapp import send_whatsapp_message_function


def main():
    uid = input("Record ID: ").strip()
    row = next((r for r in fetch_user_data_function() if r["id"] == uid), None)
    if not row:
        return "No matching record"
    number = input("Approved recipient in international format: ").strip()
    confirmed = input("Share this record's name and email? Type SEND: ") == "SEND"
    return send_whatsapp_message_function(
        number, f"{row['name']} — {row['email']}", confirmed=confirmed
    )


if __name__ == "__main__":
    print(main())
