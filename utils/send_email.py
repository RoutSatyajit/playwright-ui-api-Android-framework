import smtplib

from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

sender = "yourmail@gmail.com"
password = "app_password"

receivers = [
    "qa@company.com",
    "manager@company.com"
]

msg = MIMEMultipart()

msg["Subject"] = "Automation Execution Report"

attachment = open(
    "allure-report.zip",
    "rb"
)

part = MIMEBase(
    "application",
    "octet-stream"
)

part.set_payload(
    attachment.read()
)

encoders.encode_base64(part)

part.add_header(
    "Content-Disposition",
    "attachment; filename=allure-report.zip"
)

msg.attach(part)

server = smtplib.SMTP(
    "smtp.gmail.com",
    587
)

server.starttls()

server.login(
    sender,
    password
)

server.sendmail(
    sender,
    receivers,
    msg.as_string()
)

server.quit()