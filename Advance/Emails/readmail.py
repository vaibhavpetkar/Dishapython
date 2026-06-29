import imaplib
import email

username="samruddhighotane1@gmail.com"
password="ledtvydpbuwkaguh"

try:
    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(username,password)

    mail.select("inbox")
    status,massage = mail.search(None,"ALL")

    email_id = massage[0].split()

    print("Total Emails",len(email_id))
    last_email = email_id[-10]

    status,msg_data = mail.fetch(last_email,"(RFC822)")

    for res in msg_data:
        if isinstance(res,tuple):
            msg= email.message_from_bytes(res[1])
            print("From:",msg["From"])
            print("Subject:",msg["Subject"])


            # ✅ Get Body correctly
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    content_disposition = str(part.get("Content-Disposition"))

                    if content_type == "text/plain" and "attachment" not in content_disposition:
                        body = part.get_payload(decode=True).decode(errors="ignore")
                        print("Body:", body)
            else:
                body = msg.get_payload(decode=True).decode(errors="ignore")
                print("Body:", body)

except  Exception as e:
    print(e)
