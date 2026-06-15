from modules.gmail_sender import send_application

send_application(
    receiver_email="kannyuppu3@gmail.com",
    subject="Test Email",
    body="This is a test from Job Apply Bot.",
    resume_path="resumes/resume.pdf"
)