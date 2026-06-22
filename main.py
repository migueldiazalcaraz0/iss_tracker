from os.path import split
import smtplib
import os
import requests
from datetime import datetime, timezone

MY_LAT = 38.440430# Your latitude
MY_LONG = -122.714058 # Your longitude

my_email = "miguel.diaz.alcaraz@gmail.com"
password = os.environ.get("password")

# #If the ISS is close to my current position
# # and it is currently dark DONE
# # Then send me an email to tell me to look up.
# # BONUS: run the code every 60 seconds.


def iss_location_proximity():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    if abs(MY_LAT - iss_latitude) <=5 and abs(MY_LONG - iss_longitude) <=5:
        close = True
        return close
    else:
        print("not close bro")
        return False


def check_if_dark():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
        "tzid": "America/Los_Angeles"  # sunset ~20, sunrise ~5

    }
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    time_now = datetime.now().hour  # <-- UTC hour
    print(f"The time now is {time_now}")
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    night = False
    if time_now < sunrise or time_now > sunset:
        night = True

    return night

def send_email():
    if check_if_dark() and iss_location_proximity():
        with smtplib.SMTP(host="smtp.gmail.com", port=587) as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(my_email, to_addrs=my_email, msg="Look up!")
    else:
        print("Not sending email not above")









send_email()
