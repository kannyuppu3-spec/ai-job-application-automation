import base64
import mimetypes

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

message["To"] = "your_email@gmail.com"
message["Subject"] = "Application for Python Developer"

message.set_content(
    """
Dear Recruiter,

I am interested in the Python Developer role.

Please find my resume attached.

Regards,
Kanna
"""
)

file_path = "resumes/resume.pdf"

mime_type, _ = mimetypes.guess_type(file_path)

maintype, subtype = mime_type.split("/")

with open(file_path, "rb") as fp:
    message.add_attachment(
        fp.read(),
        maintype=maintype,
        subtype=subtype,
        filename="resume.pdf"
    )

raw_message = base64.urlsafe_b64encode(
    message.as_bytes()
).decode()

service.users().messages().send(
    userId="me",
    body={"raw": raw_message}
).execute()

print("Resume Sent Successfully!")