# Archive Unread Mailing Lists with 10 Lines of Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import imaplib, os, email
m = imaplib.IMAP4_SSL("imap.mail.com")
m.login(os.getenv("U"), os.getenv("P"))
m.select("INBOX")
q = 'HEADER List-Unsubscribe ""'
_, ids = m.search(None, q)
for i in ids[0].split()[:3]:
    _, b = m.fetch(i, "(RFC822.HEADER)")
    s = email.message_from_bytes(b[0][1])
    print(f"DRY RUN: {s['Subject'][:25]}")
