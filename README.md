# Student Placement Predictor

This project predicts whether a student will be placed based on academic and personal factors.

## Features

- Machine learning model comparing **Logistic Regression** and **Random Forest** to identify the most reliable approach
- Engineered an `avg_academic_score` feature (aggregate of 10th, 12th, degree, and MBA percentages) to boost prediction accuracy
- Logistic Regression selected as the final model (~88% accuracy, outperforming Random Forest at ~77% on this dataset)
- Deployed behind an interactive Streamlit web app for real-time predictions

## How to run

```
pip install -r requirements.txt
streamlit run app.py
```
