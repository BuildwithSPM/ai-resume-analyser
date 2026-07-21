from pathlib import Path

PATH_ROOT = Path(__file__).parent.parent /'prompts'

def load_prompt(
        feature_name: str,
        prompt_name: str
) -> str:
    
    prompt_path = (
        PATH_ROOT 
        / feature_name 
        / f"{prompt_name}.md")
    if not prompt_path.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {prompt_path}"
        )
    return prompt_path.read_text(
        encoding="utf-8"
        )