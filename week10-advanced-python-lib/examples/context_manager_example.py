import os
from pathlib import Path

from advanced_python_lib.core.context_managers import temp_chdir


if __name__ == "__main__":
    original_directory = Path.cwd()

    print("Original directory:")
    print(original_directory)

    with temp_chdir(original_directory.parent):
        print("\nInside context:")
        print(Path.cwd())

    print("\nAfter context:")
    print(Path.cwd())

    print("\nDirectory restored:", Path.cwd() == original_directory)