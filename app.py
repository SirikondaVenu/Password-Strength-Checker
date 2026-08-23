from flask import Flask, render_template, request, jsonify
import secrets
import string
import math

app = Flask(__name__)

def analyze_password(password):
    score = 0
    suggestions = []
    length = len(password)

    if length >= 12:
        score += 30
    elif length >= 8:
        score += 20
    else:
        suggestions.append("Use at least 12 characters.")

    checks = [
        (any(c.islower() for c in password), 15, "Add lowercase letters."),
        (any(c.isupper() for c in password), 15, "Add uppercase letters."),
        (any(c.isdigit() for c in password), 15, "Add numbers."),
        (any(c in string.punctuation for c in password), 15, "Add special characters.")
    ]
    for ok, points, tip in checks:
        if ok:
            score += points
        else:
            suggestions.append(tip)

    common = {"password", "123456", "12345678", "qwerty", "admin", "letmein", "welcome"}
    if password.lower() in common:
        score = min(score, 20)
        suggestions.append("Avoid common passwords.")

    if length and len(set(password)) < max(3, length // 3):
        score = max(0, score - 10)
        suggestions.append("Avoid repeating the same characters.")

    if score >= 85:
        strength = "Very Strong"
    elif score >= 65:
        strength = "Strong"
    elif score >= 40:
        strength = "Medium"
    else:
        strength = "Weak"

    entropy = 0
    charset = 0
    if any(c.islower() for c in password): charset += 26
    if any(c.isupper() for c in password): charset += 26
    if any(c.isdigit() for c in password): charset += 10
    if any(c in string.punctuation for c in password): charset += len(string.punctuation)
    if charset and length:
        entropy = round(length * math.log2(charset), 1)

    return {
        "score": min(score, 100),
        "strength": strength,
        "suggestions": suggestions,
        "entropy": entropy
    }

def generate_password(length=16):
    length = max(8, min(int(length), 64))
    pools = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        string.punctuation
    ]
    password = [secrets.choice(pool) for pool in pools]
    all_chars = "".join(pools)
    password += [secrets.choice(all_chars) for _ in range(length - len(password))]
    secrets.SystemRandom().shuffle(password)
    return "".join(password)

@app.route("/")
def index():
    return render_template("index.html")

@app.post("/api/check")
def check():
    data = request.get_json(silent=True) or {}
    return jsonify(analyze_password(data.get("password", "")))

@app.get("/api/generate")
def generate():
    try:
        length = int(request.args.get("length", 16))
    except ValueError:
        length = 16
    return jsonify({"password": generate_password(length)})

if __name__ == "__main__":
    app.run(debug=True)
