jobs = []

def add_job(
    title,
    company,
    location,
    link
):
    jobs.append({
        "title": title,
        "company": company,
        "location": location,
        "link": link
    })