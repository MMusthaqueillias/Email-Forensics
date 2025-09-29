
import imaplib
import email
import sqlite3
import matplotlib.pyplot as plt

# Step 1: Collect Email Data
def fetch_emails():
    mail = imaplib.IMAP4_SSL('imap.gmail.com')
    mail.login(#Add Email Here.., #Add google code)
    mail.select('inbox')
    result, data = mail.search(None, 'ALL')
    email_ids = data[0].split()

    emails = []

    for email_id in email_ids:
        result, email_data = mail.fetch(email_id, '(RFC822)')
        raw_email = email_data[0][1]
        emails.append(raw_email)

    mail.logout()
    return emails

# Step 2: Parsing Emails
def parse_emails(emails):
    parsed_emails = []

    for raw_email in emails:
        msg = email.message_from_bytes(raw_email)
        parsed_emails.append({
            'subject': msg['subject'],
            'from': msg['from'],
            'to': msg['to'],
            'body': msg.get_payload()
        })

    return parsed_emails

# Step 3: Email Analysis
def analyze_emails(parsed_emails):
    email_senders = {}

    for parsed_email in parsed_emails:
        sender = parsed_email['from']
        if sender in email_senders:
            email_senders[sender] += 1
        else:
            email_senders[sender] = 1

    return email_senders

# Step 4: Visualization
def visualize_sender_counts(email_senders):
    plt.bar(email_senders.keys(), email_senders.values())
    plt.xlabel('Senders')
    plt.ylabel('Email Count')
    plt.title('Email Sender Distribution')
    plt.xticks(rotation=45)
    plt.show()

def store_sender_counts_in_database(email_senders):
    conn = sqlite3.connect('email_analysis.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS EmailAnalysis (
            sender TEXT PRIMARY KEY,
            email_count INTEGER
        )
    ''')

    for sender, count in email_senders.items():
        cursor.execute('INSERT INTO EmailAnalysis VALUES (?, ?)', (sender, count))

    conn.commit()
    conn.close()

def main():
    # Fetch emails
    emails = fetch_emails()

    # Parse emails
    parsed_emails = parse_emails(emails)

    # Analyze emails
    email_senders = analyze_emails(parsed_emails)
    print("Email Sender Counts:", email_senders)

    # Visualize sender counts
    visualize_sender_counts(email_senders)

  
    store_sender_counts_in_database(email_senders)

if __name__ == '__main__':
    main()