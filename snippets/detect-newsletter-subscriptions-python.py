# Detect Newsletter Clutter with 10 Lines of Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import imaplib

m = imaplib.IMAP4_SSL("imap.mail.com")
m.login("team@work.com", "app-token")
m.select("INBOX", readonly=True)
query = '(HEADER List-Unsubscribe "")'
_, [uids] = m.search(None, query)
flagged = uids.split()
print(f"Dry run: {len(flagged)} found")
print("Inbox untouched (readonly=True)")
