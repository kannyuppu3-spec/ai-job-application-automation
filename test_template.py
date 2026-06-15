def load_template():
    with open(
        "templates/email_template.txt",
        "r",
        encoding="utf-8"
    ) as f:
        return f.read()

template = load_template()

email_body = template.format(
    job_title="Python Developer"
)

print(email_body)