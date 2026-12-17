# German Apartment Rental Price Prediction Using Machine Learning

## Project Overview

A machine learning model will be developed that predicts the monthly cold rent of apartments in Germany based on property characteristics.

In this project, the historical apartment rentals dataset and several regression algorithms will be used to find an appropriate prediction model.

## Business Problem

Prediction of apartment rental prices may be difficult since there are various factors affecting it like location, living area, number of rooms, age of the building, and others.

The goal of the project is to create a machine learning model that will estimate monthly cold rent based on property characteristics.

## Dataset

- **Source:** Kaggle – Apartment Rental Offers in Germany
- **Target variable:** `baseRent`
- **Prediction unit:** Euros per month
- **Dataset:** Historical rental listings from 2018–2020

## Models Used

The following regression models were developed and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

Random Forest was selected as the final model based on its validation performance.

## Model Performance

Final test results:

| Metric | Result |
| MAE | €108.54 |
| RMSE | €183.14 |
| R² | 0.8512 |

The performance of the model was done using chronological data split where February 2020 is the last testing month.

## Application

A Streamlit web application allows users to enter apartment characteristics and receive an estimated monthly cold rent.

## Project Files

- `business_project_model.ipynb` – Model development, data preparation and evaluation.
- `best_model.joblib` – Saved trained machine learning pipeline.
- `german_house_prediction.py` – Streamlit prediction application.
- `business_project_visuals.docx` – Project visualisations.
- `requirements.txt` – Python dependencies.

## Installation and Usage

1. Clone or download the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Run the application:

   `streamlit run german_house_prediction.py`

## Limitations

The dataset contains historical rental listings rather than current market information. Therefore, predictions should be interpreted as estimates based on historical patterns and should not be treated as current market valuations.

## Technologies Used

Python, pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Joblib and Streamlit.