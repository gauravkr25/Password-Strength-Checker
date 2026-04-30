import re
import math
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

COMMON_PASSWORDS = {"password", "123456", "qwerty", "admin", "password123", "letmein"}

def calculate_entropy(password):
    if not password:
        return 0, 0
    
    pool_size = 0
    if re.search(r"[a-z]", password): pool_size += 26
    if re.search(r"[A-Z]", password): pool_size += 26
    if re.search(r"[0-9]", password): pool_size += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): pool_size += 32

    if pool_size == 0:
        return 0, 0
    
    entropy = len(password) * math.log2(pool_size)
    return entropy, pool_size

def get_crack_time(entropy):
    if entropy < 28: return "Instantly"
    if entropy < 35: return "A few seconds"
    if entropy < 59: return "A few hours to days"
    if entropy < 79: return "Months to years"
    return "Centuries"

def evaluate_password(password):
    feedback = []
    
    if password.lower() in COMMON_PASSWORDS:
        return {
            "strength": "Compromised",
            "color": "#8b0000", # Dark Red
            "width": "100%",
            "feedback": ["This password is too common or has been compromised."],
            "crack_time": "Instantly",
            "entropy": 0
        }

    entropy, pool_size = calculate_entropy(password)
    crack_time = get_crack_time(entropy)

    if len(password) < 8: feedback.append("Increase length to at least 8 characters.")
    if not re.search(r"[A-Z]", password): feedback.append("Add uppercase letters.")
    if not re.search(r"[0-9]", password): feedback.append("Add numbers.")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): feedback.append("Add special characters.")

    if entropy < 28:
        strength, color, width = "Very Weak", "#ff4d4d", "20%"
    elif entropy < 35:
        strength, color, width = "Weak", "#ffa64d", "40%"
    elif entropy < 59:
        strength, color, width = "Good", "#e6e600", "60%"
    elif entropy < 79:
        strength, color, width = "Strong", "#2eb82e", "80%"
    else:
        strength, color, width = "Very Strong", "#009933", "100%"
        feedback.append("Excellent password!")

    return {
        "strength": strength, 
        "color": color, 
        "width": width,
        "feedback": feedback,
        "crack_time": crack_time,
        "entropy": round(entropy, 2)
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    data = request.get_json()
    password = data.get('password', '')
    return jsonify(evaluate_password(password))

if __name__ == '__main__':
    app.run(debug=True)