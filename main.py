import whisper 
import requests
from dotenv import load_dotenv 
import os 
import textwrap 
import smtplib 
from email.mime.text import MIMEText 
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

load_dotenv()
# transcribing wav to txt 
model = whisper.load_model("small")

audio_file = "sample.wav"

text = model.transcribe(audio_file)['text']

token = os.getenv("hugging_face_token2")
# summarizing the txt 
api_url = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
header = {"Authorization" : "Bearer" + " " + token}

data = {
    "inputs" : text 
}

respone = requests.post(api_url,headers=header,json=data)

result = respone.json()
txt = result[0]['summary_text'] 
# creating file with summary text 


text = textwrap.fill(txt,width=60)

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(text)


## code for mailing 

receiver_email = "surendrakatari444@example.com"
  

subject = "Summary of the Audio"
body = "Hello boss, here is the summary of your audio transcription."

#  Create the email
msg = MIMEMultipart()
msg['From'] = "sender@gmail.com"
msg['To'] = "receiver@gmail.com"
msg['Subject'] = subject 
msg.attach(MIMEText(body,"plain"))

file_name = "summary.txt"
with open(file_name,"rb") as attachment :
    part = MIMEBase("application","octet-stream") 
    part.set_payload(attachment.read())

encoders.encode_base64(part)

part.add_header(
    "Content-disposition",
    f"inline ; filename={file_name}"
)

msg.attach(part)
#  Connect to Gmail SMTP server and send email
smtp_server = "smtp.gmail.com"
smtp_port = 587 

sender_email = "surendrakatari353@gmail.com"
password = os.getenv("gmail_pass")

server = smtplib.SMTP(smtp_server,smtp_port) 
server.starttls() 
server.login(sender_email,password)
server.sendmail(sender_email,msg['TO'],msg.as_string())
server.quit()

print("Email sent successfully!") 
