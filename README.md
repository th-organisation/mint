Nothing to see here.

Example usage: will add random commits, between 5 and 200 total, to example-repo
```bash
python commits.py example-repo --min 5 --max 200 --user-name "Display Name" --user-email "example@example.org" -u https://username:token@github.com/username/example-repo.git
```

Another example: add random commits, between 5 and 200 total, with a 50% chance of not adding any commits, to example-repo
```bash
python commits.py example-repo --min 5 --max 200 -z 0.5 --user-name "Display Name" --user-email "example@example.org" -u https://username:token@github.com/username/example-repo.git
```

## Automated

Automated example using crontab:

To add & push commits every hour, with `commits.py` in `~/example` and our repository at `~/example/repo`
```
0 * * * * /bin/python3 /home/name/example/commits.py /home/name/example/repo --min 5 --max 200 -z 0.5 --user-name "Display Name" --user-email "example@example.org" -u https://username:token@github.com/username/example-repo.git
```

Initialize the repository at `~/example/repo` before adding that line to your crontab using `crontab -e`.
