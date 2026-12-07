import getpass
import os
from telethon import TelegramClient
from telethon.sessions import StringSession

def required(name):
    value = os.getenv(name, "").strip()
    if not value:
        value = input(f"{name}: ").strip()
    if not value:
        raise SystemExit(f"Missing {name}")
    return value

def main():
    api_id = int(required("API_ID"))
    api_hash = required("API_HASH")
    phone = input("Phone number (international format, e.g. +964...): ").strip()

    with TelegramClient(StringSession(), api_id, api_hash) as client:
        client.start(
            phone=phone,
            code_callback=lambda: input("Telegram login code: ").strip(),
            password=lambda: getpass.getpass("2FA password (if enabled): ")
        )
        session_string = client.session.save()

    # Restrict the output file to the current user on POSIX systems.
    path = "session_string.txt"
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(session_string)

    print("\nSession generated and saved to session_string.txt")
    print("The session value was not printed. Keep this file private.")
    print("Next: gh secret set SESSION_STRING < session_string.txt")

if __name__ == "__main__":
    main()
