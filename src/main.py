#from src.analysers.resume_analyser import ResumeAnalyzer
from utils.prompt_loader import load_prompt
from utils.prompt_renderer import render_prompt
from utils.prompt_builder import build_prompt
from pathlib import Path

def main():
    #analyzer = ResumeAnalyzer()

    print("=" * 60)
    print("AI Resume Analyzer")
    print("=" * 60)

    resume = input(
        "\n paste resume text:\n\n"
    )

    prompt = build_prompt(
        feature_name="resume_analysis",
        prompt_name="user",
        variables={
            "resume_text": resume
        }
    )
    print(prompt)

    
    #print("Analyzing")


    #result = analyzer.analyze(resume)

    #print(result)

if __name__ == "__main__":
    main()
