import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg.set_content("Hola, este es un mensaje automatico de Python")

msg['Subject'] = "Mensaje automatico"
msg['From'] = "juliomendoza450@gmail.com"
msg['To'] = "folia3d@gmail.com"

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(user="juliomendoza450@gmail.com", password= "uuco uowg ijmk rlte")
    smtp.send_message(msg)

print("Correo enviado automaticamente 🔰")

