import os 
import time 


import requests
from dotenv import load_dotenv
import pandas as pd


BATCH_SIZE = 20
LOGIN_URL = "https://www.space-track.org/ajaxauth/login"

load_dotenv()

username = os.getenv("SPACETRACK_USERNAME")
password = os.getenv("SPACETRACK_PASSWORD")


session = requests.Session()
login_response = session.post(
    LOGIN_URL,
    data={"identity": username, "password": password},
)

selected = pd.read_csv("data/selected_satellites.csv")

ids = selected["NORAD_CAT_ID"].tolist()
print(len(ids))

tables = []
for start in range(0, len(ids), BATCH_SIZE):
    batch = ids[start:start + BATCH_SIZE]
    batch_text = []
    for satellite_id in batch:
        batch_text.append(str(satellite_id))

    ids_text = ",".join(batch_text)
    url = f"https://www.space-track.org/basicspacedata/query/class/gp_history/NORAD_CAT_ID/{ids_text}/EPOCH/%3E2026-02-01/predicates/NORAD_CAT_ID,EPOCH,MEAN_MOTION,ECCENTRICITY,BSTAR,MEAN_MOTION_DOT/orderby/EPOCH%20asc/format/json"
    response = session.get(url)
    batch_table = pd.DataFrame(response.json())
    tables.append(batch_table)
    print("batch starting at", start, "status", response.status_code, "rows", len(batch_table))
    time.sleep(5)


tle_history = pd.concat(tables, ignore_index=True)
print(len(tle_history))
print(tle_history.head())

tle_history.to_csv("data/tle_history.csv", index=False)
