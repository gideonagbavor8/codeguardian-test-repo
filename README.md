# codeguardian-test-repo

A deliberately insecure sample repository used to test security scanners.

**This code is a test fixture. It is not a real application and must never be
used in production.**

## Purpose

CodeGuardian AI clones a public GitHub repository and runs Bandit, Semgrep and
a dependency audit over it. This repository is intentionally tiny so a scan
produces a short, readable list of findings that is easy to verify by hand.

## Contents

| File | Purpose |
| --- | --- |
| `app.py` | Three intentional Python security issues |
| `requirements.txt` | Two clean, widely used packages |
| `README.md` | This file |

## Expected findings

`app.py` should produce these Bandit results:

| Rule | Severity | Issue |
| --- | --- | --- |
| B404 | LOW | `subprocess` module imported |
| B602 | HIGH | `subprocess` call with `shell=True` |
| B311 | LOW | `random` used for a security-sensitive value |
| B324 | HIGH | Weak MD5 hash used on a password |

`requirements.txt` pins current releases with no known advisories, so the
dependency audit should come back empty.

## Safety

Nothing here is destructive. There is no malware, no credential access, no
network activity, and no persistence. The only side effect is listing files in
the current directory. The insecure patterns exist solely to give a static
analyser something to detect.
