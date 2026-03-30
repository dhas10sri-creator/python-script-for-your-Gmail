from email.message import EmailMessage
import ssl
import smtplib

email_sender ="dhas10sri@gmail.com"
email_password="mvap bdep gidq gfge"


email_receiver ="dhas10sri@gmail.com"

subject="Forgot to reply"

body="""
 Write the Python Script and update in Git Hub and share link of this
"""

em=EmailMessage()
em['From']=email_sender
em['To']=email_receiver
em['Subject']=subject

em.set_content(body)

context = ssl.create_default_context()
with smtplib.SMTP_SSL("smtp.gmail.com",465,context=context)as smtp:
    smtp.login(email_sender,email_password)
    smtp.sendmail(email_sender,email_receiver,em.as_string())
