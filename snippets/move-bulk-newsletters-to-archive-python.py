# Move Bulk Newsletters to Archive with Python
# From the CodeToCapital YouTube channel. Test on a copy of your files first.
import imaplib
m = imaplib.IMAP4_SSL("imap.mail.com")
m.login("user@mail.com", "app-pass")
m.select("INBOX")
_, ids = m.search(None, 'HEADER List-ID ""')
for num in ids[0].split():
    print("Archive preview:", num.decode())
    # m.copy(num, "Archive")  # live
m.logout()
