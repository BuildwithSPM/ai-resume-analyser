from src.analysers.resume_analyser import ResumeAnalyzer

def main():
    analyzer = ResumeAnalyzer()

    print("=" * 60)
    print("AI Resume Analyzer")
    print("=" * 60)

    resume = input(
        "\n paste resume text:\n\n"
    )
    print("Analyzing")
    result = analyzer.analyze(resume)

    print(result)

if __name__ == "__main__":
    main()
