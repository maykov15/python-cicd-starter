"""Application logic for the CI/CD starter project."""

import logging
import sys

SUCCESS = 0
APPLICATION_ERROR = 1


def build_greeting(name: str = "World") -> str:
    """Return a greeting for the supplied name.

    Args:
        name: Name to include in the greeting.

    Returns:
        A formatted greeting string.

    Raises:
        ValueError: If name is empty or contains only whitespace.
    """
    cleaned_name = name.strip()

    if not cleaned_name:
        raise ValueError("name must not be empty")

    return f"Hello {cleaned_name}!"


def main() -> int:
    """Run the application and return a pipeline-friendly exit code."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    try:
        print(build_greeting())
    except Exception:
        logging.exception("Application failed")
        return APPLICATION_ERROR

    return SUCCESS


if __name__ == "__main__":
    sys.exit(main())
