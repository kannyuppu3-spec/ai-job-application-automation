import base64
from email.message import EmailMessage

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

creds = Credentials.from_authorized_user_file(
    "token.json",
    SCOPES
)

service = build(
    "gmail",
    "v1",
    credentials=creds
)

message = EmailMessage()

message["To"] = "kannyuppu3@gmail.com"
message["Subject"] = "Test Email From Python"

message.set_content(
    "Hello Kanny! Gmail API is working successfully."
)

raw_message = base64.urlsafe_b64encode(
    message.as_bytes()
).decode()

send_message = (
    service.users()
    .messages()
    .send(
        userId="me",
        body={"raw": raw_message}
    )
    .execute()
)

print("Email Sent Successfully!")
print(send_message["id"])