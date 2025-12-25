import os
import sendgrid
from agents import function_tool
from typing import Dict
from sendgrid.helpers.mail import Email, To, Content, Mail

@function_tool
def send_email(subject: str, html_body: str) -> Dict[str, str]:
    sg = sendgrid.SendGridAPIClient(api_key=os.environ.get("SENDGRID_API_KEY"))
    from_email = Email("#") # Replace with your verified sender
    to_email = To("ihor.butenko.25@kse.org.ua") # Replace with recipient email
    content = Content("text/html", html_body)
    mail = Mail(from_email, to_email, subject, content)
    response = sg.client.mail.send.post(request_body=mail.get())
    return {"status": "success"}