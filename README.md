# Password Strength Checker

A modern Flask + HTML/CSS/JavaScript application that evaluates password security and generates strong passwords.

## Features
- Live password strength analysis
- 0–100 security score
- Weak / Medium / Strong / Very Strong classification
- Character-type checks
- Entropy estimate
- Security suggestions
- Cryptographically secure password generation using Python `secrets`
- Adjustable generated-password length
- Show/hide password
- Copy generated password
- Responsive UI

## Run locally

```bash
python -m venv venv
```

### Windows
```bash
venv\Scripts\activate
```

### macOS/Linux
```bash
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Start:
```bash
python app.py
```

Open:
`http://127.0.0.1:5000`

> This project is for educational/demo purposes. Do not send real passwords to an untrusted server.
