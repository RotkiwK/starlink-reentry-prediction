import io

import pandas as pd
import requests 


SPACE_WEATHER_URL = "https://celestrak.org/SpaceData/SW-Last5Years.csv"

response = requests.get(SPACE_WEATHER_URL)
space_weather = pd.read_csv(io.StringIO(response.text))
print(len(space_weather))
print(space_weather[["DATE", "F10.7_OBS", "F10.7_OBS_LAST81", "AP_AVG"]].tail())

space_weather.to_csv("data/space_weather.csv", index=False)
