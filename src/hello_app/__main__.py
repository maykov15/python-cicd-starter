"""Allow the package to run with: python -m hello_app."""

import sys

from hello_app.app import main

if __name__ == "__main__":
    sys.exit(main())
