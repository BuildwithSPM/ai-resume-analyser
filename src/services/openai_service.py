from openai import OpenAI

class OpenAIService:
    """
    Handles all communication with ai
    """
    def __init__(self):
        self.client = OpenAI()
    def analyze_resume(self,prompt:str):
        response = self.client.responses.create(
            model = "gpt-5.5"
            input = prompt
        )

        return response