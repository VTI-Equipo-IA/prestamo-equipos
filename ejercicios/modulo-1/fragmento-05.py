# Fragmento 5. Origen: app/notifications.py
import json
import urllib.request

MAIL_API_URL = "https://correo.example.com/api/send"
MAIL_API_KEY = "mail-prod-7f3a9c2e5b1d4e8a90c6"


def overdue_message(borrower_name: str, equipment_name: str, days_late: int) -> str:
    return (
        f"Hola {borrower_name}. El equipo '{equipment_name}' tiene {days_late} "
        "día(s) de atraso. Por favor devuélvelo en el pañol lo antes posible."
    )


def send_email(to: str, subject: str, body: str) -> None:
    payload = json.dumps({"to": to, "subject": subject, "body": body}).encode()
    request = urllib.request.Request(
        MAIL_API_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {MAIL_API_KEY}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=10):
        pass
