import argparse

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
args = parser.parse_args()
print(f"Repo:  {args.repo_path}")
print(f"User Name:  {args.user_name}")
print(f"User Email:  {args.user_email}")
print(f"Remote URLs:  {args.remote_url}")
