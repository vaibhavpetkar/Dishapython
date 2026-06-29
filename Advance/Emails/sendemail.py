import smtplib

from_mail ="samruddhighotane1@gmail.com"
mail_pass="ledtvydpbuwkaguh"
to_mail = "sutarsakshi098@gmail.com"
msg ="""

    Subject: Welcome To Samruddhi Travals
    
Hello Vaibhav Sir,

Welcome To  Samruddhi Travals

contact use on www.samruddhitravals.com
"""
try:
    server = smtplib.SMTP("smtp.gmail.com","587")
    server.starttls()
    server.login(from_mail,mail_pass)
    server.sendmail(from_mail,to_mail,msg)
    print("Email Send Succsessfully")
except Exception as e:
    print(e)


