import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import GroupShuffleSplit

SCALE_HEIGHT_KM = 60
SATELLITE_COLUMNS = ["ALTITUDE_KM", "ALTITUDE_RATE_KM_PER_DAY", "ECCENTRICITY", "BSTAR", "MEAN_MOTION_DOT"]


def physics_prediction(table, scale_height):
    altitude = table["ALTITUDE_KM"]
    speed = -table["ALTITUDE_RATE_KM_PER_DAY"]
    days = ((scale_height / speed) * (1 - np.exp(-(altitude - 200) / scale_height))).clip(lower=0)
    return days


features = pd.read_csv("data/features.csv")
X = features[SATELLITE_COLUMNS]
y = features["DAYS_UNTIL_REENTRY"]
groups = features["NORAD_CAT_ID"]

splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train_rows, test_rows = next(splitter.split(X, y, groups))
X_train = X.iloc[train_rows]
X_test = X.iloc[test_rows]
y_train = y.iloc[train_rows]
y_test = y.iloc[test_rows]

median_days = y_train.median()
lazy_error = (median_days - y_test).abs()
physics_days = physics_prediction(X_test, SCALE_HEIGHT_KM)
physics_error = (physics_days - y_test).abs()
satellite_model = HistGradientBoostingRegressor(loss="absolute_error", random_state=42)
satellite_model.fit(X_train, y_train)
satellite_days = satellite_model.predict(X_test)
satellite_error = (satellite_days - y_test).abs()

print("Lazy baseline:", round(lazy_error.mean(), 1), "days")
print("Physics baseline:", round(physics_error.mean(), 1), "days")
print("Model:", round(satellite_error.mean(), 1), "days")