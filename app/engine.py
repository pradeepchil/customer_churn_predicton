import pandas as pd
import joblib
from pathlib import Path

#-Path Setup
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR/'models'/'model.pkl'
ENCODER_PATH = BASE_DIR / 'models'/ 'encoders.pkl'

def churn_prediction(age, gender, tenure, usage_frequency, support_calls,
       payment_delay, subscription_type, contract_length, total_spend,
       last_interaction):
    
    #-Load the attributes
    model = joblib.load(MODEL_PATH)
    encoders = joblib.load(ENCODER_PATH)

    #-Create a columns for DataFrame
    cols = ['age',
            'gender',
            'tenure',
            'usage_frequency',
            'support_calls',
            'payment_delay',
            'subscription_type',
            'contract_length',
            'total_spend',
            'last_interaction'
            ]
    #-Create functions for encode the categorical data

    def gender_():
        return encoders["gender"].transform([gender])[0]
    def subs_():
        return encoders["subscription_type"].transform([subscription_type])[0]
    def cont_():
        return encoders["contract_length"].transform([contract_length])[0]


    #-Prepare the input
    data = [[age, gender_(), tenure, usage_frequency, support_calls,
       payment_delay, subs_(), cont_(), total_spend,last_interaction]]
    
    input_df = pd.DataFrame(data,columns=cols)

    prediction = model.predict(input_df)[0]

    prob = model.predict_proba(input_df)[0][1]

    label = 'Customer is Likely to Churn' if prediction == 1 else 'Customer is Likely to Stay'

    return prediction,label,prob