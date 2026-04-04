import requests

GOOGLE_API_KEY = "AIzaSyAMHPEl92GqptLLxO9M2zTOkR5jAYTJrKQ"
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=" + GOOGLE_API_KEY

class IAHeadHunterChatbot:
    def _ask_gemini(self, prompt):
        headers = {"Content-Type": "application/json"}
        data = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ]
        }
        try:
            response = requests.post(API_URL, headers=headers, json=data, timeout=30)
            response.raise_for_status()
            result = response.json()
            return result["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            return f"[Error consultando Gemini: {str(e)}]"

    def chat(self, message, context=None):
        prompt = f"Eres un asistente de IA especializado en recursos humanos. Responde en español. {message}"
        return self._ask_gemini(prompt)

    def analyze_cv(self, cv_text, job_requirements=None):
        prompt = f"Analiza el siguiente CV y compáralo con estos requisitos de trabajo. Responde en español y de forma profesional.\nCV: {cv_text}\nRequisitos: {job_requirements}"
        return self._ask_gemini(prompt)

    def compare_candidates(self, candidates, job_requirements=None):
        prompt = f"Compara los siguientes candidatos con los requisitos del puesto. Responde en español y de forma profesional.\nCandidatos: {candidates}\nRequisitos: {job_requirements}"
        return self._ask_gemini(prompt)

    def generate_interview_questions(self, cv_text, job_requirements=None):
        prompt = f"Genera 5 preguntas de entrevista para este candidato, basadas en su CV y los requisitos del puesto. Responde solo con las preguntas en español.\nCV: {cv_text}\nRequisitos: {job_requirements}"
        return self._ask_gemini(prompt) 