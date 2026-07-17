🚀 Customer Churn Prediction API

A Machine Learning API built using FastAPI to predict whether a customer is likely to churn based on customer information. The project demonstrates an end-to-end machine learning workflow, from model training to API deployment.
----------------------

📌 Project Overview

Customer churn prediction helps businesses identify customers who are likely to discontinue their services. Early prediction allows companies to take proactive steps to improve customer retention.

This project uses a trained Machine Learning classification model and exposes it through a FastAPI REST API for real-time predictions.
----------------------

🛠️ Tech Stack
Pythonx
Pandas
NumPy
Scikit-learn
FastAPI
Pydantic
Joblib
Uvicorn
----------------------

# 📂 Project Structure

Customer_Churn_Prediction/
│
├── app/
│   ├── __init__.py
│   ├── engine.py
│   ├── main.py
│   └── schemas.py
│
├── cleaned_data/
│   └── cleaned_data.csv
│
├── datasets/
│   └── customer_churn.csv
│
├── models/
│   ├── encoders.pkl
│   └── model.pkl
│
├── src/
│   ├── __init__.py
│   ├── data_ingestion.py
│   ├── data_transformation.py
│   └── model_trainer.py
│
├── .gitignore
├── .python-version
├── churn_prediction.ipynb
├── main_train.py
├── pyproject.toml
├── README.md
├── requirements.txt
└── uv.lock
----------------------

⚙️ Features
Customer churn prediction using a trained ML model
FastAPI REST API
Input validation using Pydantic
Label encoding for categorical features
Model serialization using Joblib
Interactive Swagger API documentation
----------------------

🚀 Installation

Clone the repository

git clone <repository-url>

Move into the project folder

cd Customer_Churn_Prediction

Install dependencies

pip install -r requirements.txt
or
uv add -r requirements.txt 

Run the application

uvicorn app.main:app --reload
or
uv run uvicorn app.main:app --reload
----------------------

📘 API Documentation

After running the application, open:

http://127.0.0.1:8000/docs

Swagger UI allows you to test the API directly from your browser.
----------------------

📥 Sample Request
{
  "age": 42,
  "gender": "Male",
  "tenure": 46,
  "usage_frequency": 27,
  "support_calls": 5,
  "payment_delay": 8,
  "subscription_type": "Premium",
  "contract_length": "Quarterly",
  "total_spend": 438,
  "last_interaction": 30
}
----------------------

📤 Sample Response
{
    "Prediction":1,
    "Predicted_label":"Customer Likely to Churn",
    "Probability":1
}


Prediction Meaning

0 → Customer is Not Likely to Churn
1 → Customer is Likely to Churn
----------------------

📊 Model Information

Algorithm: DecisionTreeClassifier
Task: Binary Classification
Target Variable: Churn
----------------------

📈 Future Improvements

Docker deployment
Cloud deployment
Model monitoring
CI/CD integration
Authentication for API endpoints
----------------------

👨‍💻 Author

Pradeep

If you found this project useful, feel free to ⭐ the repository.
----------------------