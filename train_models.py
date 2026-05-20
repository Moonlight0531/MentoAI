import pandas as pd
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
import pickle
import os

# Paths
MENTOR_DATA = "/home/n-2k31/project/data/mentor_df_risk_score"
STUDENT_DATA = "/home/n-2k31/project/data/student_df_risk_score"
MODEL_DIR = "/home/n-2k31/project/ml_models"

def train_mentor_model():
    if not os.path.exists(MENTOR_DATA):
        print("Mentor data not found.")
        return
    
    df = pd.read_csv(MENTOR_DATA)
    features = [
        'coursework_struggle', 'withdrawn', 'reduced_communication',
        'stress_irritation', 'anxiety', 'initiation',
        'participation_balance', 'deadline_extensions',
        'work_consistency', 'enthusiasm', 'confidence'
    ]
    
    X = df[features]
    y = df['risk_score']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = XGBRegressor(n_estimators=100, max_depth=4, learning_rate=0.1, random_state=42)
    model.fit(X_train, y_train)
    
    with open(os.path.join(MODEL_DIR, "mentor_model.pkl"), "wb") as f:
        pickle.dump(model, f)
    print("Mentor model trained and saved.")

def train_student_model():
    if not os.path.exists(STUDENT_DATA):
        print("Student data not found.")
        return
    
    df = pd.read_csv(STUDENT_DATA)
    features = [
       'anxiety', 'overwhelm', 'social_anxiety', 'life_balance', 'motivation',
       'confidence_life', 'procrastination',
       'academic_confidence', 'social_behavior', 'support_system'
    ]
    
    # Filter only available features in this dataset
    available_features = [f for f in features if f in df.columns]
    X = df[available_features]
    y = df['risk_score']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = XGBRegressor(n_estimators=100, max_depth=4, learning_rate=0.1, random_state=42)
    model.fit(X_train, y_train)
    
    with open(os.path.join(MODEL_DIR, "student_model.pkl"), "wb") as f:
        pickle.dump(model, f)
    print("Student model trained and saved.")

if __name__ == "__main__":
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)
    train_mentor_model()
    train_student_model()
