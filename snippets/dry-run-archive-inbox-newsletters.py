# Dry-Run Archive Inbox Newsletters with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import imaplib

box = imaplib.IMAP4_SSL("imap.mail.com")
box.login("user@work.com", "app_pass")
box.select("INBOX")
_, [ids] = box.search(None, "ALL")
for mid in ids.split()[:5]:
    _, d = box.fetch(mid, "(BODY[HEADER])")
    if b"List-Unsubscribe" in d[0][1]:
        print("Dry run:", mid.decode())
