"""Avisos por correo a quienes tienen préstamos atrasados.

El envío real se hace contra un servicio externo. La clave se lee desde la
configuración (variable de entorno MAIL_API_KEY) y nunca se escribe en el código.
"""

import json
import urllib.request

from app.config import settings


def overdue_message(borrower_name: str, equipment_name: str, days_late: int) -> str:
    return (
        f"Hola {borrower_name}. El equipo '{equipment_name}' tiene {days_late} "
        "día(s) de atraso. Por favor devuélvelo en el pañol lo antes posible."
    )


def send_email(to: str, subject: str, body: str) -> None:
    if not settings.mail_api_key:
        raise RuntimeError("Falta configurar MAIL_API_KEY")
    payload = json.dumps({"to": to, "subject": subject, "body": body}).encode()
    request = urllib.request.Request(
        settings.mail_api_url,
        data=payload,
        headers={
            "Authorization": f"Bearer {settings.mail_api_key}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=10):
        pass
