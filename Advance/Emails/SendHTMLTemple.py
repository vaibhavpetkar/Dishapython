try:
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(from_mail, mail_pass)
    server.send_message(msg)
    server.quit()
    print("Email Sent Successfully")
except Exception as e:
    print(e)