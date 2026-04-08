# If you want to run all tests - write python main.py / or uv run main.py cause I used uv as a packet manager also don't forget to install all packages from requirements.txt

# If you want to run only login or nav tests - python main.py -k login/navigation

# If you want to get HTML report - python main.py --html=report.html or any name you want

import subprocess
import sys
from pathlib import Path


def main() -> None:
    report_path = Path(__file__).parent / "reports" / "report.html"
    report_path.parent.mkdir(exist_ok=True)
    extra_args = sys.argv[1:]

    cmd = [
        "pytest",
        "tests/test_e2e.py",
        "-v",
        "--tb=short",
        "--color=yes",
        f"--html={report_path}",
        "--self-contained-html",
        *extra_args,
    ]
    print("Running:", " ".join(cmd))
    sys.exit(subprocess.run(cmd).returncode)


if __name__ == "__main__":
    main()
