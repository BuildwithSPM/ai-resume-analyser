class SecretValidationError(Exception):
    """Raised when a secret is invalid."""


def validate_secret(
    name: str,
    value: str,
) -> None:

    if value is None:
        raise SecretValidationError(
            f"{name} is missing."
        )

    if not value.strip():
        raise SecretValidationError(
            f"{name} is empty."
        )

    if len(value) < 10:
        raise SecretValidationError(
            f"{name} appears invalid."
        )