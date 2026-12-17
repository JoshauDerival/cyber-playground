# Bigger Practice Targets (Docker)

When you've finished the labs in `labs/`, move up to these full vulnerable apps.

1. Start **Docker Desktop**.
2. In this folder, run:
   ```
   docker compose up -d
   ```
3. Open:
   | App | URL | Notes |
   |-----|-----|-------|
   | OWASP Juice Shop | http://127.0.0.1:3000 | Find the hidden score board. That's challenge #1. |
   | DVWA | http://127.0.0.1:8080 | Login `admin` / `password`, then "Create / Reset Database". |
4. When you're done: `docker compose down`

Good tools to learn with these: **Burp Suite Community**, browser DevTools, `sqlmap`.
