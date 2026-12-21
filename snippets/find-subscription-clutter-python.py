# Find Subscription Clutter in 9 Lines of Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import imaplib
m = imaplib.IMAP4_SSL("imap.mail.com")
m.login("me@work.com", "app-pass")
m.select("INBOX")
q = 'HEADER List-Unsubscribe ""'
_, [uids] = m.search(None, q)
for u in uids.split():
    print(f"DRY RUN: archive {u.decode()}")
m.logout()
