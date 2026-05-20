import pickle
import os
import numpy as np
import pandas as pd
from typing import List, Dict, Tuple

MODEL_DIR = "/home/n-2k31/project/ml_models"
STUDENT_MODEL_PATH = os.path.join(MODEL_DIR, "student_model.pkl")
MENTOR_MODEL_PATH = os.path.join(MODEL_DIR, "mentor_model.pkl")

# Feature lists exactly as in project_final.py
STUDENT_FEATURES = [
    'anxiety', 'overwhelm', 'social_anxiety', 'life_balance', 'motivation',
    'confidence_life', 'procrastination',
    'academic_confidence', 'social_behavior', 'support_system'
]

MENTOR_FEATURES = [
    'coursework_struggle', 'withdrawn', 'reduced_communication',
    'stress_irritation', 'anxiety', 'initiation',
    'participation_balance', 'deadline_extensions',
    'work_consistency', 'enthusiasm', 'confidence'
]

class RiskService:
    def __init__(self):
        self.student_model = self._load_model(STUDENT_MODEL_PATH)
        self.mentor_model = self._load_model(MENTOR_MODEL_PATH)

    def _load_model(self, path):
        if os.path.exists(path):
            with open(path, "rb") as f:
                return pickle.load(f)
        return None

    def compute_student_score(self, responses: Dict[str, float]) -> float:
        if not self.student_model:
            # Fallback to simple weighted average if model not found
            return sum(responses.values()) / len(responses) * 10 
        
        df = pd.DataFrame([responses])[STUDENT_FEATURES]
        score = self.student_model.predict(df)[0]
        return float(score)

    def compute_mentor_score(self, responses: Dict[str, float]) -> float:
        if not self.mentor_model:
            return sum(responses.values()) / len(responses) * 10
        
        df = pd.DataFrame([responses])[MENTOR_FEATURES]
        score = self.mentor_model.predict(df)[0]
        return float(score)

    def get_risk_level(self, score: float) -> str:
        if score < 40: return "Low"
        if score < 70: return "Medium"
        return "High"

    def get_top_factors(self, student_resp: Dict, mentor_resp: Dict = None) -> List[str]:
        factors = []
        # Logic: find features with highest values (since higher usually means higher risk in this setup)
        # For a more robust explainability, we'd use SHAP, but feature values are a good proxy here.
        all_resps = {**student_resp}
        if mentor_resp:
            all_resps.update(mentor_resp)
        
        # Sort by value descending
        sorted_factors = sorted(all_resps.items(), key=lambda x: x[1], reverse=True)
        return [f"{k.replace('_', ' ')}" for k, v in sorted_factors[:3]]

risk_service = RiskService()
