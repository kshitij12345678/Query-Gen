import os
import sqlite3
import json
import numpy as np
from collections import Counter
from typing import List, Dict, Tuple, Optional

# Gemini API integration
import requests

class GeminiSQLAgent:
    def __init__(self, db_path='videos.db', gemini_api_key=None, model='gemini-1.0-flash-latest'):
        self.db_path = db_path
        self.gemini_api_key = gemini_api_key or os.getenv('GEMINI_API_KEY')
        self.model = model
        assert self.gemini_api_key, "Gemini API key must be set."

    def gemini_request(self, prompt: str, temperature=0.2, max_tokens=1024) -> str:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.gemini_api_key}"
        headers = {"Content-Type": "application/json"}
        data = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens}
        }
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        return response.json()['candidates'][0]['content']['parts'][0]['text']

    def enhance_query(self, user_query: str, prompt_tuning: Optional[str] = None) -> str:
        prompt = prompt_tuning or (
            f"Transform this video search query into a single, clear sentence.\nOriginal: '{user_query}'\nRules: Make it complete, concise, and under 12 words. Focus on weather, road, vehicle, collision, time. Return only the enhanced query."
        )
        return self.gemini_request(prompt, temperature=0.1, max_tokens=50).strip()

    def generate_sql_query(self, user_query: str, enhanced_query: str, schema: List[str], field_values: Dict[str, List[str]], prompt_tuning: Optional[str] = None) -> str:
        prompt = prompt_tuning or (
            f"You are a SQL query generator for a video database.\nUser Query: '{user_query}'\nEnhanced Query: '{enhanced_query}'\nTable: videos\nColumns: {', '.join(schema)}\nActual Values: {field_values}\nRules: Use collision_type for crashes, use exact values, select camera_media_id, embedding_text, short_summary, long_description. Generate ONLY the SQL query."
        )
        sql_query = self.gemini_request(prompt, temperature=0.1, max_tokens=1000).strip()
        if sql_query.startswith('```sql'):
            sql_query = sql_query.replace('```sql', '').replace('```', '').strip()
        return sql_query

    def execute_sql_query(self, sql_query: str):
        conn = sqlite3.connect(self.db_path)
        try:
            cursor = conn.execute(sql_query)
            candidates = cursor.fetchall()
            return candidates
        except sqlite3.Error as e:
            print(f"SQL Error: {e}")
            print(f"Failed query: {sql_query}")
            return []
        finally:
            conn.close()

    # Add BM25, semantic scoring, and hybrid ranking methods here (to be refactored from notebook)

# ...additional methods for scoring and details to be added next...
