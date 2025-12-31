from gmail_service import get_gmail_service
from rules import should_delete
from config import DELETE_ENABLED
from logger import log_action

def clean_promotional_emails():
    service = get_gmail_service()

    results = service.users().messages().list(
        userId='me',
        labelIds=['INBOX'],
        maxResults=50
    ).execute()

    messages = results.get('messages', [])

    if not messages:
        print("No emails found.")
        return

    for msg in messages:
        message = service.users().messages().get(
            userId='me',
            id=msg['id'],
            format='metadata',
            metadataHeaders=['From', 'Subject']
        ).execute()

        headers = message['payload']['headers']
        labels = message.get('labelIds', [])

        sender = ''
        subject = ''

        for h in headers:
            if h['name'] == 'From':
                sender = h['value']
            elif h['name'] == 'Subject':
                subject = h['value']

        delete_flag = should_delete(sender, labels)
        action = "DELETE" if delete_flag else "KEEP"

        print("From:", sender)
        print("Subject:", subject)
        print("Labels:", labels)
        print("Action:", action)
        print("-" * 60)

        # Log every decision
        log_action(sender, subject, action)

        # Only move to Trash if DELETE_ENABLED is True
        if delete_flag and DELETE_ENABLED:
            service.users().messages().modify(
                userId='me',
                id=msg['id'],
                body={
                    'addLabelIds': ['TRASH'],
                    'removeLabelIds': ['INBOX']
                }
            ).execute()

if __name__ == "__main__":
    clean_promotional_emails()
