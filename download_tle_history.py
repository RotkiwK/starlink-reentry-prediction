import os 
import time 
import pandas as pd

import requests
from dotenv import load_dotenv


BATCH_SIZE = 20

selected = pd.read_csv("data/selected_satellites.csv")

ids = selected["NORAD_CAT_ID"].tolist()
print(len(ids))



for start in range(0, len(ids), BATCH_SIZE):
    batch = ids[start:start + BATCH_SIZE]
    batch_text = []
    for satellite_id in batch:
        batch_text.append(str(satellite_id))

    ids_text = ",".join(batch_text)
    url = f"https://www.space-track.org/basicspacedata/query/class/gp_history/NORAD_CAT_ID/{ids_text}/EPOCH/%3E2026-02-01/predicates/NORAD_CAT_ID,EPOCH,MEAN_MOTION,ECCENTRICITY,BSTAR,MEAN_MOTION_DOT/orderby/EPOCH%20asc/format/json"
    print(url)