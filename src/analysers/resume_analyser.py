from src.prompts.prompt_manager import build_resume_analysis_prompt
from src.services.openai_service import OpenAIService
from src.parser.response_parser import ResponseParser


class ResumeAnalyzer:

    def __init__(self):

        self.ai_service = OpenAIService()
        self.parser = ResponseParser()

    def analyze(self, resume_text: str):

        prompt = build_resume_analysis_prompt(
            resume_text
        )

        response = self.ai_service.analyze_resume(
            prompt
        )

        result = self.parser.extract_text(
            response
        )

        return result