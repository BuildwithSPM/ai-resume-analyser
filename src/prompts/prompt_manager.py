def build_resume_analysis_prompt(resume_text:str)->str:
    """
    Builds the prompt for resume analysis
    """

    prompt = f"""
you are an experienced Technical receuiter.
Analyse the following resume.
Resume:
{resume_text}
Return:
-Candidate Name
-Technical skills
-Soft skills
-Years of experience
-Strengths
-Weaknesses
-Oversall score [0-100]
-Recommandation
"""
    return prompt