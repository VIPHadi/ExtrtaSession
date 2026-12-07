# Telegram Session Generator

Generate your own Telethon StringSession on a trusted local computer. This project does not send the session to Telegram Saved Messages, print it, or commit it to GitHub.

## 1. Install

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Get `API_ID` and `API_HASH` from https://my.telegram.org and set them as environment variables, or enter them when prompted:

```bash
# macOS/Linux
export API_ID="your_api_id"
export API_HASH="your_api_hash"

# Windows PowerShell
$env:API_ID="your_api_id"
$env:API_HASH="your_api_hash"
```

## 2. Generate

```bash
python generate_session.py
```

Enter your phone number and the login code Telegram sends you. If two-step verification is enabled, enter its password when prompted. Never share the code or password.

The script writes `session_string.txt` with restrictive file permissions where supported. The session value is never printed.

## 3. Store as a GitHub repository secret

Install and authenticate the GitHub CLI (`gh`), select the repository, then run:

```bash
gh auth login
gh secret set SESSION_STRING < session_string.txt
```

You can also add it manually under your repository:
Settings → Secrets and variables → Actions → New repository secret.

Delete the local `session_string.txt` after confirming the secret is saved. It is ignored by Git, but still exists locally until you remove it.

## Security

- Do not send session strings to Saved Messages, chats, issue trackers, or logs.
- Do not commit `session_string.txt`, `.session` files, API hashes, or bot tokens.
- A session string can grant account access. If exposed, terminate the session from Telegram Settings → Devices.
- GitHub Actions secrets are available to workflows according to GitHub's security rules; do not expose them in workflow output or to untrusted pull-request code.
