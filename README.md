# Secure Coding Review: Login System
Task 3 of the CodeAlpha Cyber Security Internship.

**By:** Hamna Rashid

## Files
- `vulnerable_login.py`: original insecure code
- `secure_login.py`: improved code
- `bandit_report.txt`: static analysis output (Bandit)

## Findings

| # | Vulnerability | Risk | Fix |
|---|---|---|---|
| 1 | Hardcoded password | Anyone who reads the code gets the password | Never store passwords in source code |
| 2 | Weak password (`12345`) | Easy to guess | Long password with mixed characters |
| 3 | No attempt limit | Brute-force attacks possible | Lock after 3 failed attempts |
| 4 | Plain-text comparison | A leak exposes real passwords | Store a salted hash (PBKDF2) and compare safely |
| 5 | Password visible while typing | Shoulder surfing | Use `getpass` |

## Method
1. Manual code review of `vulnerable_login.py`
2. Static analysis with Bandit 1.9.4 (`python -m bandit <file>`)
3. Fixes applied in `secure_login.py`, then scanned again

## Bandit results

| File | Result |
|---|---|
| `vulnerable_login.py` | 1 issue: B105 hardcoded password string `'12345'` (CWE-259, Severity: Low, Confidence: Medium) |
| `secure_login.py` | No issues identified |

Bandit found only the hardcoded password. The other findings (weak password, no attempt limit, plain-text comparison, visible password input) came from manual review, so both methods are useful together. The full output is in `bandit_report.txt`.

## Limitation
`secure_login.py` is a demo. Its example password is still in the source code so the program can run. In a real system the hash is created at sign-up and stored in a database.

## Best practices
- Keep secrets in environment variables or a secrets manager
- Hash passwords with a salt
- Limit login attempts
- Use constant-time comparison
- Enable two-factor authentication
