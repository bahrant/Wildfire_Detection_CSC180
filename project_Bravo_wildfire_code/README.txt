Project Bravo - Predictive Modelling of Wildfire Risk

This folder contains the programming/code part of the CSC-180 Project 01 wildfire risk ML application.

It includes:
- data loading
- data preprocessing
- feature engineering
- data transformation
- ML model training
- model evaluation
- single-location prediction
- simple command-line app
- basic tests

MAIN FILES
1. src/train.py
   Trains the wildfire risk classification model and saves it in models/wildfire_model.joblib.

2. src/app.py
   Simple user application. The user enters weather/topography/vegetation values and receives a wildfire risk level.

3. data/sample_wildfire_data.csv
   Small sample dataset included so the code can run immediately. Replace it later with the final team dataset.

HOW TO RUN
1. Open terminal inside this project folder.
2. Create a virtual environment:
   python -m venv .venv

3. Activate it:
   Windows:
   .venv\Scripts\activate

   Mac/Linux:
   source .venv/bin/activate

4. Install libraries:
   pip install -r requirements.txt

5. Train the model:
   python -m src.train --data data/sample_wildfire_data.csv

6. Run the prediction app:
   python -m src.app

7. Optional: run tests:
   python -m unittest discover tests

DATASET FORMAT
The CSV should include these columns:
temperature_max, temperature_avg, humidity_min, wind_speed, precipitation_7day,
elevation, slope, aspect, days_since_rain, days_since_fire, canopy_cover,
fuel_model_type, ndvi, population_density, distance_to_road, wildfire_risk

wildfire_risk target:
0 = Low risk
1 = Medium risk
2 = High risk

NOTES
- This code uses Scikit-Learn RandomForestClassifier because it is strong, beginner-friendly, and works well with tabular environmental features.
- Missing numerical data is filled with median values.
- Missing categorical data is filled with the most common value.
- Numerical features are standardized.
- Categorical features are one-hot encoded.
- The saved model contains the full preprocessing pipeline, so prediction uses the same transformations as training.
