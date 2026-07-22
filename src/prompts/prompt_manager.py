from utils.prompt_builder import build_prompt


def build_resume_analysis_prompt(resume_text:str)->str:
    """
    Builds the prompt for resume analysis
    """
    system_prompt = build_prompt(
        feature="resume_analysis",
        prompt_name = "system"
    )

    user_prompt = build_prompt(
    feature="resume_analysis",
    prompt_name="user",
    variables={
        "resume_text": resume_text
    }
)
    return system_prompt,user_prompt