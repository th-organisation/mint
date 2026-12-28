import argparse
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("repo_path", help="path to repository")
parser.add_argument(
    "-n", "--user-name",
    required=True,
    help="User name to commit with"
)
parser.add_argument(
    "-e", "--user-email",
    required=True,
    help="User email to commit with"
)
parser.add_argument(
    "-u", "--remote-url",
    nargs="+",
    required=True,
    help="One or more remote URLs to push to"
)
parser.add_argument(
    "-f", "--file",
    type=str,
    default="src",
    help="File to append to each commit"
)
parser.add_argument(
    "-m", "--min",
    type=int,
    default=0,
    help="Minimum random commits"
)
parser.add_argument(
    "-m", "--max",
    type=int,
    default=100,
    help="Maximum random commits"
)
def zero_chance_type(value: str) -> float:
    try:
        f = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"zero-chance '{value}' is not a valid float")
    if not (0.0 <= f < 1.0):
        raise argparse.ArgumentTypeError(f"zero-chance must be between 0 and 1, excluding 1. (0 <= x < 1)")
    return f
parser.add_argument(
    "-z", "--zero-chance",
    type=zero_chance_type,
    default=0,
    help="Probability of no commits this run. Overrides min. Between 0 and 1, excluding 1 (0 <= x < 1). 0 means perfectly random commits between min/max, 0.5 means 50% chance of no commits, 0.9 means only 10% chance of any commits"
)
args = parser.parse_args()
print(f"Repo:  {args.repo_path}")
print(f"User Name:  {args.user_name}")
print(f"User Email:  {args.user_email}")
print(f"Remote URLs:  {args.remote_url}")

if random.random() < args.zero_chance:
    sys.exit(0)

commits = random.randint(args.min, args.max)
if commits == 0:
    sys.exit(0)
dir = Path(args.repo_path)
file_path = dir / args.file
with file_path.open("a", encoding="utf-8") as f:
    f.write(f"Adding {commits}\n")
    for i in range(commits):
        f.write(f"{i+1}\n")
        result = subprocess.run(
            f'git add {args.file} && GIT_AUTHOR_NAME="{args.user_name}" GIT_AUTHOR_EMAIL="{args.user_email}" GIT_COMMITTER_NAME="{args.user_name}" GIT_COMMITTER_EMAIL="{args.user_email}" git commit -m "{i}"',
            cwd=args.repo_path,
            shell=True,
            capture_output=True,
            text=True,
            check=True
        )
for url in remote_url:
    try:
        result2 = subprocess.run(
            f"git push {url}"
            cwd=args.repo_path,
            shell=True,
            capture_output=True,
            text=True,
            check=True
        )
    except subprocess.CalledProcessError as e:
        print(f"ERROR (Exit code {e.returncode}) running 'git push {url}':")
        print(e.stderr.strip())
    except Exception as e:
        print(f"UNEXPECTED ERROR: {e}")
    
