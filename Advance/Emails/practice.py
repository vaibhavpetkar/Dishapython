'''
import smtplib

from_mail="samruddhighotane1@gmail.com"
mail_pass="ledtvydpbuwkaguh"
to_mail="pallavidesai2223@gmail.com"

msg="""
      
      Subject:Welcome to Samruddhi Travals

Hello Pallavi Mam,

Welcome to Samruddhi Travals

contact use on www.samruddhitravals.com
"""

try:
    server=smtplib.SMTP("smtp.gmail.com","587")
    server.starttls()
    server.login(from_mail,mail_pass)
    server.sendmail(from_mail,to_mail,msg)
    print("Email Send Succsessfully")
except Exception as e:
    print(e)

    from email.message import EmailMessage
    import smtplib

    msg = EmailMessage()
    msg.set_content("Hello, this is test email")
    msg["Subject"] = "Test Mail"
    msg["From"] = from_mail
    msg["To"] = to_mail


#attach mail
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from_mail="samruddhighotane1@gmail.com"
mail_pass="ledtvydpbuwkaguh"
to_mail="pallavidesai2223@gmail.com"

msg=MIMEMultipart("alternative")
msg["Subject"]="Welcome to samruddhi E-comm Website"
msg["From"]=from_mail
msg["To"]=to_mail


html="""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Welcome Email</title>
</head>

<body style="margin:0; padding:0; background-color:#f4f4f4; font-family:Arial, sans-serif;">

<div style="max-width:600px; margin:20px auto; background:#ffffff; border-radius:10px; overflow:hidden; box-shadow:0 0 10px rgba(0,0,0,0.1);">

    <!-- Header -->
    <div style="background:linear-gradient(45deg,#4CAF50,#2E7D32); color:white; text-align:center; padding:20px;">
        <h1 style="margin:0;">Welcome to Samruddhi E-Comm</h1>
        <p style="margin:5px 0;">Your Smart Shopping Partner 🛒</p>
    </div>

    <!-- Content -->
    <div style="padding:20px; color:#333;">
        <h2 style="color:#4CAF50;">Hello Pallavi Desai,</h2>

        <p>
            Welcome to <b>Samruddhi E-Comm</b>! 🎉  
            We are excited to have you on board.
        </p>

        <p>
            Explore a wide range of products, enjoy exclusive deals,
            and experience seamless shopping like never before.
        </p>

        <p>
            Start your journey with us and grab amazing offers today!
        </p>

        <!-- Button -->
        <a href="#" style="display:inline-block; padding:12px 20px; background:#4CAF50; color:white; text-decoration:none; border-radius:5px; margin-top:15px;">
            Start Shopping
        </a>
    </div>

    <!-- Footer -->
    <div style="background:#f1f1f1; text-align:center; padding:15px; font-size:12px; color:#777;">
        <p style="margin:5px 0;">© 2026 Samruddhi E-Comm | All Rights Reserved</p>
        <p style="margin:5px 0;">If you did not sign up, please ignore this email.</p>
    </div>
</div>
</body>
</html>
"""

msg.attach(MIMEText(html,"html"))
try:
    server=smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(from_mail,mail_pass)
    server.send_message(msg)
    server.quit()
    print("Email Sent Successfully")
except Exception as e:
    print(e)
'''

import imaplib
import email



username="samruddhighotane1@gmail.com"
password="ledtvydpbuwkaguh"

try:
    mail=imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(username,password)

    mail.select("inbox")
    status,message=mail.search(None,"ALL")

    email_id=message[0].split()

    print("Total Emails",len(email_id))
    last_email=email_id[-1]

    status,msg_data=mail.fetch(last_email,"RFC822")


    for res in msg_data:
        if isinstance(res,tuple):
                msg=email.message_from_bytes(res[1])
                print("From:",msg["From"])
                print("Subject:",msg["Subject"])


                if msg.is_multipart():
                     for part in msg.walk():
                        content_type=part.get_content_type()
                        content_disposition = str(part.get("Content-Disposition"))

                        if content_type=="text/plain"and"attachment"not in content_disposition:
                            body=part.get_payload(decode=True).decode(errors="ignore")
                            print("Body:",body)
                else:
                       body=msg.get_payload(decode=True).decode(errors="ignore")
                       print("Body:",body)
except Exception as e:
   print(e)
