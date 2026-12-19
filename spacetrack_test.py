import os

import requests
from dotenv import load_dotenv

LOGIN_URL = "https://www.space-track.org/ajaxauth/login"
ISS_TLE_URL = "https://www.space-track.org/basicspacedata/query/class/gp/norad_cat_id/25544/format/tle"



load_dotenv()

username = os.getenv("SPACETRACK_USERNAME")
password = os.getenv("SPACETRACK_PASSWORD")


session = requests.Session()
login_response = session.post(
    LOGIN_URL,
    data={"identity": username, "password": password},
)

ISS_TLE_URL = "https://www.space-track.org/basicspacedata/query/class/gp/norad_cat_id/25544/format/tle"

iss_response = session.get(ISS_TLE_URL)



print(login_response.status_code)
print(login_response.text)
print(iss_response.text)