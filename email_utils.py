
import requests
from django.conf import settings


def send_email_via_nodemailer(
    to_email,
    subject,
    html_content,
    text_content=None
):
    email_service_url = settings.EMAIL_SERVICE_URL

    if not email_service_url:
        print("ERROR: EMAIL_SERVICE_URL is not configured.")
        return False

    payload = {
        "to": to_email,
        "subject": subject,
        "html": html_content,
        "text": text_content or "",
    }

    try:
        response = requests.post(
            email_service_url.rstrip("/") + "/send-email",
            json=payload,
            timeout=20,
        )

        response.raise_for_status()

        result = response.json()

        if result.get("success"):
            print(f"Email successfully sent to {to_email}")
            return True

        print(f"Email service error: {result}")
        return False

    except requests.exceptions.RequestException as error:
        print(f"Email connection failed: {error}")
        return False

    except Exception as error:
        print(f"Unexpected email error: {error}")
        return False
