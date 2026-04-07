import requests
import selectorlib
import smtplib, ssl
import os
import time
import sqlite3


"INSERT INTO events VALUES('tigers','tigers city','2088.10.14')"
"SELECT * FROM events WHERE date='2088.10.15'"

URL = "https://programmer100.pythonanywhere.com/tours/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36'
                  ' (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
connection = sqlite3.connect("data.db")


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
    row = extracted.split(",")
    row = [item.strip() for item in row]
    cursor = connection.cursor()
    cursor.execute("INSERT INTO events VALUES(?,?,?)", row)
    connection.commit()

def read(extracted):
    row = extracted.split(",")
    row = [item.strip() for item in row]
    Band, city, date = row
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM events WHERE Band=? AND city=? AND date=?", (Band, city, date))
    rows = cursor.fetchall()
    print(rows)
    return rows

if __name__ == "__main__":
    while True:
        scraped = scrape(URL)
        extracted = extract(scraped)
        print(extracted)

        if extracted != "No upcoming tours":
            row = read(extracted)
            if not row:
                store(extracted)
                send_email("Hey - New event was found!")
        time.sleep(2)