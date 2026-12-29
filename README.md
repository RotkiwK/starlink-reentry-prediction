# Predicting Starlink re-entry
This project predicts how many days a Starlink satellite has left before it re-enters the atmosphere. It uses public orbit data from Space-Track.org. The model was trained and tested on 241 satellites that re-entered between August and December 2026.

## Results

| Method | Average error on unseen satellites |
|---|---|
| Lazy baseline (always guess the median) | 66.7 days |
| Physics formula | 54.3 days |
| **Gradient boosting model** | **22.1 days** |

In the last 30 days before re-entry, the model is off by 3.0 days on average, compared with 5.6 days for the physics formula.

![Error by horizon](images/error_by_horizon.png)

![Predicted vs true](images/predicted_vs_true.png)

The model is less reliable more than about 200 days before re-entry, where its predictions are usually too short. At that point, the satellites are still high up, and those with 200 or 300 days left look almost the same to the model.

## A data leak I found

My first model used solar activity as an input and was wrong by only 16.7 days on average, which looked great. However, a model that knew nothing about the satellites, only the solar data, was still off by just 30.0 days on average, better than my physics formula (54.3 days). All the satellites re-entered in the same few months, so the solar data was basically telling the model what date it was. I removed it, and the error went up to 22.1 days, but this is a result I can trust more.

## Limitations

All the re-entries happened within five months (August to December 2026), so I don't know how well the model would work in a different period, for example when the Sun is more active.
I only used satellites that had already re-entered, so I don't know how accurate it would be for the ones that are still in orbit.

## How it works

1. Download the list of re-entered Starlink satellites and their orbit history from Space-Track.org.
2. Calculate each satellite's altitude and how fast it is descending.
3. Split by satellite, so that no satellite is in both the training and the test set (192 for training, 49 for testing).
4. Compare a gradient boosting model with two baselines: always guessing the median, and a physics formula based on an exponential atmosphere.

## How to run it

The data is not included in this repository. To download it, you need a free Space-Track.org account.

Install the packages:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdir -p data
```

Create a file called `.env` in the main folder with your login:

```
SPACETRACK_USERNAME=your_username
SPACETRACK_PASSWORD=your_password
```

Then run these steps in order, from the main folder:

1. `python src/download_decayed_list.py`
2. `notebooks/02_choose_satellites.ipynb`
3. `python src/download_tle_history.py`
4. `python src/download_space_weather.py`
5. `notebooks/04_days_until_reentry.ipynb`
6. `notebooks/06_clean_and_features.ipynb`
7. `python src/train_model.py`

The full analysis, with the leak experiment and the plots, is in `notebooks/08_model.ipynb`.