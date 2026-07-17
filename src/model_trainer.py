from sklearn.tree import DecisionTreeClassifier
import joblib
import os

def train_model(X_train,y_train,model_save_path):

    #-Initializing the Model
    model = DecisionTreeClassifier(random_state=42)

    #-Train (Fit) the model
    model.fit(X_train,y_train)

    #-Make Directory
    os.makedirs(os.path.dirname(model_save_path),exist_ok=True)

    #-Save the Model
    joblib.dump(model,model_save_path)

    print(f'✅ Model Trained and Saved Successfully at: {model_save_path}')

    return model
