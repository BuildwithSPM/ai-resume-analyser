from openai import OpenAI

class OpenAIService:
    """
    Handles all communication with ai
    """
    def __init__(self):
        self.client = OpenAI()
