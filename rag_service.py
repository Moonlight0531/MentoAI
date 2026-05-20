import json
import requests
import os
from typing import List

OLLAMA_URL = "http://localhost:11434/api/generate"
KNOWLEDGE_BASE_PATH = "/home/n-2k31/project/data/wellbeing_tips.json"

class RAGService:
    def __init__(self):
        self.knowledge_base = self._load_kb()

    def _load_kb(self):
        if os.path.exists(KNOWLEDGE_BASE_PATH):
            with open(KNOWLEDGE_BASE_PATH, "r") as f:
                return json.load(f)
        return {
            "stress": ["Practice deep breathing", "Take short breaks", "Prioritize tasks"],
            "anxiety": ["Mindfulness meditation", "Reduce caffeine", "Talk to a peer"],
            "procrastination": ["Break tasks into 15-min chunks", "Use the Pomodoro technique"],
            "default": ["Ensure 7-8 hours of sleep", "Maintain a consistent study schedule"]
        }

    def get_recommendations(self, score: float, risk_level: str, top_factors: List[str]) -> List[str]:
        # Simple RAG: Match factors to KB
        context_tips = []
        for factor in top_factors:
            for key, tips in self.knowledge_base.items():
                if key in factor.lower():
                    context_tips.extend(tips)
        
        if not context_tips:
            context_tips = self.knowledge_base["default"]

        prompt = f"""
        Student Wellbeing Support.
        Risk Level: {risk_level} (Score: {score}/100)
        Identified Factors: {', '.join(top_factors)}
        Contextual Tips: {', '.join(context_tips)}
        
        Provide 3-5 actionable and supportive suggestions for a mentor to help this student.
        Format as a JSON list of strings.
        """
        
        try:
            response = requests.post(OLLAMA_URL, json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False,
                "format": "json"
            }, timeout=30)
            
            if response.status_code == 200:
                result = response.json().get("response", "[]")
                return json.loads(result)
        except Exception as e:
            print(f"Ollama error: {e}")
            
        # Fallback to KB
        return list(set(context_tips))[:5]

rag_service = RAGService()
