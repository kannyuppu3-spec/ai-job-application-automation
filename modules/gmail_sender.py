from email.message import EmailMessage
import os
import base64

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


def send_application(receiver_email, subject, body, resume_path):

    creds = Credentials.from_authorized_user_file(
        "token.json",
        ["https://www.googleapis.com/auth/gmail.send"]
    )

    service = build("gmail", "v1", credentials=creds)

    message = EmailMessage()

    message["To"] = receiver_email
    message["Subject"] = subject

    message.set_content(body)

    with open(resume_path, "rb") as f:
        resume_data = f.read()

    message.add_attachment(
        resume_data,
        maintype="application",
        subtype="pdf",
        filename=os.path.basename(resume_path)
    )

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    send_message = {
        "raw": encoded_message
    }

    service.users().messages().send(
        userId="me",
        body=send_message
    ).execute()

    print("Email Sent Successfully!")