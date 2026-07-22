from utils.prompt_loader import load_prompt
from utils.prompt_renderer import render_prompt

def build_prompt(
        feature_name: str,
        prompt_name: str,
        variables: dict[str, str],
) -> str:
    """
    load and render a prompt template with provided variables.
    """

    prompt_template = load_prompt(
        feature_name,
        prompt_name
    )

    prompt = render_prompt(
        prompt_template,
        variables
    )

    return prompt