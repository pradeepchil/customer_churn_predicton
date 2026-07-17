from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import joblib
import os


def transform_data(df,target_column,encoder_save_path):

    #-Encoding Categorical columns

    encoders = {}

    for col in df.select_dtypes(include='object').columns.tolist():
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    #-Split into Feature and Target

    X = df.drop(target_column,axis=1)
    y = df[target_column]

    #-Split into train and test

    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

    #-Make Directory
    
    os.makedirs(os.path.dirname(encoder_save_path),exist_ok=True)
    
    #-Save Encoder into PKL file

    joblib.dump(encoders,encoder_save_path)

    print(f'✅Encoder Saved at:{encoder_save_path}')

    return X_train,X_test,y_train,y_test
