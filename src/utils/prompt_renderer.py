import re

_PATTERN = re.compile(r"\{\{(.*?)\}\}")

def render_prompt(template: str, variables: dict[str, str]) -> str:
    """
    Replace template variables with provided values.

    Example:
    {resume_text}
    """

    matches = _PATTERN.findall(template)

    rendered = template

    for variable in matches:
        key = variable.strip()

        if key not in variables:
            raise ValueError(f"Missing prompt variable: {key}")
        
        rendered = rendered.replace(
            "{{" + variable + "}}",
            variables[key],
        )
    return rendered





    def replace(match):
        key = match.group(1).strip()
        return str(variables.get(key, match.group(0)))

    return _PATTERN.sub(replace, template)