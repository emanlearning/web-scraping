import requests
import selectorlib
import smtplib, ssl
import os
import time

URL = "https://programmer100.pythonanywhere.com/tours/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36'
                  ' (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

def scrape(url):
    """scrape the data from url"""
    response = requests.get(url, headers=HEADERS)
    source = response.text
    return source

def extract(source):
    """extract data from source"""
    extractor = selectorlib.Extractor.from_yaml_file("extract.yaml")
    value = extractor.extract(source)["tours"]
    return value

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    SENDER = "g.eeman3742@gmail.com"
    PASSWORD = "cfre qehs yclj jrtq"
    RECEIVER = "g.eeman3742@gmail.com"

    content = ssl.create_default_context()
    with smtplib.SMTP_SSL(host, port, context=content) as server:
        server.login(SENDER, PASSWORD)
        server.sendmail(SENDER, RECEIVER, message)

    print("Email was sent!")

def store(extracted):
    with open("data.txt", "a") as file:
        file.write(extracted + "\n")

def read(extracted):
    with open("data.txt", "r") as file:
        return file.read()

if __name__ == "__main__":
    while True:

        scraped = scrape(URL)
        extracted = extract(scraped)
        content = read(extracted)
        print(extracted)
        if extracted != "No upcoming tours":
            if extracted not in content:
                store(extracted)
                send_email("Hey - New event was found!")
        time.sleep(2)