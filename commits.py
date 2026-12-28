import argparse
import os
import random
import subprocess
import sys
from pathlib import Path

def zero_chance_type(value: str) -> float:
    try:
        f = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' is not a valid float")
    if not 0.0 <= f < 1.0:
        raise argparse.ArgumentTypeError("must satisfy 0 <= x < 1")
    return f

parser = argparse.ArgumentParser()
parser.add_argument("repo_path", help="path to repository")
parser.add_argument("--user-name", required=True, help="User name to commit with")
parser.add_argument("--user-email", required=True, help="User email to commit with")
parser.add_argument("-u", "--remote-url", nargs="+", required=True,
                    help="One or more remote URLs to push to")
parser.add_argument("-f", "--file", default="activity.log", help="File to append to")
parser.add_argument("--min", type=int, default=0, help="Minimum random commits")
parser.add_argument("--max", type=int, default=100, help="Maximum random commits")
parser.add_argument("-z", "--zero-chance", type=zero_chance_type, default=0.0,
                    help="Probability (0 <= x < 1) of skipping this run entirely")
args = parser.parse_args()

if not 0 <= args.min <= args.max:
    parser.error("require 0 <= min <= max")

if random.random() < args.zero_chance:
    sys.exit(0)

commits = random.randint(args.min, args.max)
if commits == 0:
    sys.exit(0)

env = {
    **os.environ,
    "GIT_AUTHOR_NAME": args.user_name,
    "GIT_AUTHOR_EMAIL": args.user_email,
    "GIT_COMMITTER_NAME": args.user_name,
    "GIT_COMMITTER_EMAIL": args.user_email,
    "GIT_TERMINAL_PROMPT": "0",  # fail instead of waiting for HTTPS credentials
}

def git(*cmd):
    return subprocess.run(["git", *cmd], cwd=args.repo_path, env=env,
                          capture_output=True, text=True, check=True)

file_path = Path(args.repo_path) / args.file

for i in range(1, commits + 1):
    with file_path.open("a", encoding="utf-8") as f:
        if i == 1:
            f.write(f"Adding {commits}\n")
        f.write(f"{i}\n")
    try:
        git("add", "--", args.file)
        git("commit", "-m", str(i), "--", args.file)
    except subprocess.CalledProcessError as e:
        sys.exit(f"Commit {i} failed: {e.stderr or e.stdout}")

failed = False
for url in args.remote_url:
    try:
        git("push", url, "HEAD")
        print(f"Pushed to {url}")
    except subprocess.CalledProcessError as e:
        failed = True
        print(f"Push to {url} failed: {e.stderr.strip()}", file=sys.stderr)

sys.exit(1 if failed else 0)
