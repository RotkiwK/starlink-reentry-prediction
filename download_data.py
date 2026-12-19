import os

import pandas as pd

import requests
from dotenv import load_dotenv


LOGIN_URL = "https://www.space-track.org/ajaxauth/login"
DECAYED_STARLINKS_URL = "https://www.space-track.org/basicspacedata/query/class/satcat/SATNAME/~~STARLINK/OBJECT_TYPE/PAYLOAD/DECAY/%3C%3Enull-val/orderby/DECAY%20desc/format/json"


load_dotenv()

username = os.getenv("SPACETRACK_USERNAME")
password = os.getenv("SPACETRACK_PASSWORD")


session = requests.Session()
login_response = session.post(
    LOGIN_URL,
    data={"identity": username, "password": password},
)


decayed_response = session.get(DECAYED_STARLINKS_URL)

decayed = pd.DataFrame(decayed_response.json())



print(len(decayed))
print(decayed[["SATNAME", "NORAD_CAT_ID", "LAUNCH", "DECAY"]].head())

decayed.to_csv("data/starlink_decayed.csv", index=False)


