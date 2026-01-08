import requests
from datetime import datetime
import smtplib
import time



MY_EMAIL = "daniel.ortega.leon.mx@gmail.com"
MY_PASSWORD = "emri rjgy pzdz moly"
RECIPIENT_EMAIL = "grrddn@gmail.com"

MY_LAT = 8.916726 # Your latitude
MY_LONG = -79.590206 # Your longitude

while True:
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    #Your position is within +5 or -5 degrees of the ISS position.

    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now()

    if MY_LAT - 5 <= iss_latitude <= MY_LAT + 5 and MY_LONG - 5 <= iss_longitude <= MY_LONG + 5:
        print("The ISS is close to you")
        if time_now.hour < sunrise or time_now.hour > sunset:
            print("The ISS is close to you and it is dark")
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=MY_PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs=RECIPIENT_EMAIL,
                msg="Subject: Look Up\n\nThe ISS is above you in the sky!"
            )
    else:
        print("The ISS is close to you but it is not dark")
    time.sleep(60)


print(iss_latitude, iss_longitude)
print(MY_LAT, MY_LONG)

#If the ISS is close to my current position
# and it is currently dark
# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.



