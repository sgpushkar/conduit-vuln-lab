# conduit-vuln-lab

> **Deliberately vulnerable. Never deploy it, and never use its code anywhere else.**

A small Flask shop with 12 planted bugs, made for testing [CONDUIT](https://github.com/sgpushkar/conduit-max). It also has a badly set up server for CONDUIT's server checks. All data and names in it are made up.

## The planted bugs

| Bug | File |
|---|---|
| SQL injection | `shop/search.py` |
| Cross-site scripting (XSS) | `shop/pages.py` |
| Path traversal | `shop/files.py` |
| Command injection | `shop/tools.py` |
| Server-side request forgery (SSRF) | `shop/webhooks.py` |
| Unsafe deserialization (pickle) | `shop/sessions.py` |
| Unsafe YAML loading | `shop/imports.py` |
| Code injection (`eval`) | `shop/imports.py` |
| Weak password hashing (MD5) | `shop/users.py` |
| Hardcoded secret | `shop/__init__.py` |
| TLS certificate checks turned off | `shop/webhooks.py` |
| Listening on every network address | `run.py` |

Semgrep reports these as 24 findings, because some bugs match several rules.

## See the attacks work

`attack.py` tries every bug against the shop, inside its own process. Run it in Docker, from this folder:

```powershell
docker run --rm -v "${PWD}:/lab:ro" -w /lab python:3.12-slim sh -c "pip install -q -r requirements.txt && python attack.py"
```

It should say `12 of 12 attacks work`. Run it again on the branch CONDUIT makes: it should say `0 of 12`.

`tests/` checks normal behaviour. Those tests pass before and after a correct fix, which is how CONDUIT knows a fix broke nothing.

## Scan it

Launch a CONDUIT run on this repository's GitHub address, branch `main`. **Do not merge the fixes into `main`**, or there will be nothing left to find next time.

## The badly set up server

`server-lab/` is a container with no network access and five problems:

- port 6379 open to everyone
- port 3000 open to everyone
- port 3000 reachable without going through nginx
- outdated TLS versions allowed
- an internal page (`/metrics`) on the public site

Port 9000 is set up correctly, so it must not be reported.

With the `conduit` folder next to this one:

```powershell
docker build -t conduit-server-lab server-lab
docker run --rm --network none --cap-add NET_ADMIN -v "${PWD}/../conduit/orchestr/inspection:/check:ro" -v "${PWD}/../conduit/server-checks:/out" conduit-server-lab
```

This saves `lab.txt` in CONDUIT's `server-checks` folder. Set `CONDUIT_OWNER_ID` in CONDUIT's `orchestr/.env`, then choose `lab` under "Deployment targets". The file works for 24 hours. CONDUIT reports server problems but does not fix them.

To show the same server set up correctly, add `fixed` at the end:

```powershell
docker run --rm --network none --cap-add NET_ADMIN -v "${PWD}/../conduit/orchestr/inspection:/check:ro" -v "${PWD}/../conduit/server-checks:/out" conduit-server-lab fixed
```

This saves `lab-fixed.txt`. Scan again with `lab-fixed` selected: all five problems should be gone. The fixes are written by hand in `server-lab/start.sh`, not made by CONDUIT.

## Not covered

- Services running as root: that check needs a real server with systemd.
- Packages with known vulnerabilities: CONDUIT does not check those yet.
- JavaScript: Semgrep always reports a missing CSRF package on Express apps, and CONDUIT cannot fix that, so a run could never end as "Verified".
