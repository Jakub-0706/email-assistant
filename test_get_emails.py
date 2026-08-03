from gmail_reader import get_gmail_service, get_recent_emails

service = get_gmail_service()
emails = get_recent_emails(service, max_results=5)

for email in emails:
    print(f"Od: {email['from']}")
    print(f"Temat: {email['subject']}")
    print("--------")