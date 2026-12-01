import pandas as pd 
import math 


MU = 398600.4418          # Earth's gravitational parameter, km^3/s^2
EARTH_RADIUS_KM = 6378.137  # Earth's equatorial radius, km

def altitude_from_mean_motion(mean_motion):
    # convert mean motion from revolutions per day to radians per second
    n_rad_per_s = (mean_motion * 2 * math.pi) / 86400
    orbit_radius = (MU / (n_rad_per_s ** 2)) ** (1 / 3)
    altitude = orbit_radius - EARTH_RADIUS_KM
    return altitude




tles = [
    {"EPOCH": "2024-03-01", "MEAN_MOTION": 15.5},
    {"EPOCH": "2024-03-15", "MEAN_MOTION": 15.7},
    {"EPOCH": "2024-03-29", "MEAN_MOTION": 15.9},
    {"EPOCH": "2024-04-12", "MEAN_MOTION": 16.1},
    {"EPOCH": "2024-04-19", "MEAN_MOTION": 16.3},
]

df = pd.DataFrame(tles)
df["ALTITUDE_KM"] = altitude_from_mean_motion(df["MEAN_MOTION"])
print(df)

is_low = df["ALTITUDE_KM"] < 350    # True/False for each row: is it below 350 km?
print(is_low)       

low_tles = df[is_low] # new table with only the rows where is_low is True
print(low_tles)


lowest_altitude_in_df = df["ALTITUDE_KM"].min()
print(lowest_altitude_in_df)


highest_altitude_in_df = df["ALTITUDE_KM"].max()
print(highest_altitude_in_df)


average_altitude_in_df = df["ALTITUDE_KM"].mean()
print(average_altitude_in_df)


number_of_row_df = len(df)
print(number_of_row_df)


number_of_row_low_tles = len(low_tles)
print(number_of_row_low_tles)


df.to_csv("data/tles_practice.csv", index=False)

tles_from_file = pd.read_csv("data/tles_practice.csv")
print(tles_from_file)