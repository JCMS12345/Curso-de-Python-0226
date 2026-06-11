import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg.set_content("Mensaje multiple test1")

msg['Subject'] = "Mensaje automatico"
msg['From'] = "juliomendoza450@gmail.com"
msg['To'] = "folia3d@gmail.com", "jm7835035@gmail.com","gomifuego5@gmail.com"

with open("GUIA_33551115_2026-05-19-1849384938.pdf" , "rb") as archivo:
    contenido = archivo.read()
    msg.add_attachment(contenido,maintype="application",subtype="pdf",filename="GUIA_33551115_2026-05-19-1849384938.pdf")


with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(user="juliomendoza450@gmail.com", password= "uuco uowg ijmk rlte")
    smtp.send_message(msg)

print("Correo enviado automaticamente 🔰")
