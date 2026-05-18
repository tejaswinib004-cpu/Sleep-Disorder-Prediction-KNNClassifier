# Sleep Disorder Prediction using KNN

## Project Overview

This project predicts sleep disorders using K-Nearest Neighbors (KNN).

The model analyzes health and lifestyle information to classify whether a person has:

- No Disorder
- Sleep Apnea
- Insomnia

---

## Dataset

Sleep Health and Lifestyle Dataset

Target:

Sleep Disorder

Features used:

- Gender
- Age
- Occupation
- Sleep Duration
- Quality of Sleep
- Physical Activity Level
- Stress Level
- BMI Category
- Heart Rate
- Daily Steps

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

---

## Workflow

1. Data preprocessing
2. Missing value handling
3. Label encoding
4. Train-test split
5. Standard scaling
6. KNN Classifier
7. Prediction
8. Model evaluation
9. Save model
10. Streamlit deployment

---

## Evaluation Metrics

- Accuracy Score
- Confusion Matrix
- Classification Report

---

## Run Project

Install:

pip install -r requirements.txt

Run:

streamlit run app.py

---

## Project Structure

SleepDisorder/

├── Sleep_health_and_lifestyle_dataset.csv  
├── knn.ipynb  
├── model.pkl  
├── scaler.pkl  
├── app.py  
├── requirements.txt  
└── README.md