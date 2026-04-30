# Advanced Password Strength Checker 🔐

A real-time, full-stack password strength evaluator built with Python (Flask) and Vanilla JavaScript. 

Unlike basic checkers that only look at character count, this application calculates true cryptographic **password entropy** ($E = L \times \log_2(R)$) to estimate the time it would take modern hardware to crack the password.

## ✨ Features
* **Entropy Calculation:** Calculates bits of entropy based on password length and the character pool size.
* **Estimated Crack Time:** Translates mathematical entropy into human-readable timeframes (from "Instantly" to "Centuries").
* **Compromised Password Filter:** Instantly flags commonly used or breached passwords (e.g., "password123").
* **Real-Time UI:** The frontend updates instantly as you type without reloading the page.
* **Smart Feedback:** Gives specific, actionable advice on how to improve the password.
* **Visibility Toggle:** Easily show or hide the password input.

## 🛠️ Tech Stack
* **Backend:** Python, Flask
* **Frontend:** HTML5, CSS3, JavaScript (Fetch API)

## 🚀 Installation & Setup

Follow these steps to run the project locally on your machine.

### 1. Prerequisites
Ensure you have Python installed. You can download it from [python.org](https://www.python.org/).

### 2. Clone the Repository
*(If you are using Git, otherwise just navigate to your project folder)*
```bash
git clone https://github.com/yourusername/password_checker.git
cd password_checker
```

### 3. Set Up a Virtual Environment
It is recommended to run this project inside an isolated virtual environment.

**Create the environment:**
```bash
python -m venv venv
```

**Activate the environment:**
*   **Mac/Linux:** `source venv/bin/activate`
*   **Windows (Command Prompt):** `venv\Scripts\activate.bat`
*   **Windows (PowerShell):** `venv\Scripts\Activate.ps1`

### 4. Install Dependencies
Install Flask using pip:
```bash
pip install Flask
```

### 5. Run the Application
Start the Flask development server:
```bash
python app.py
```

### 6. View the App
Open your web browser and navigate to: 
`[http://127.0.0.1:5000](http://127.0.0.1:5000)`

## 📂 Project Structure

```text
password_checker/
│
├── venv/                 # Virtual environment (ignored in git)
├── .gitignore            # Git ignore file
├── app.py                # Python backend & logic
├── README.md             # Project documentation
└── templates/
    └── index.html        # Frontend UI
```

## 📝 Usage
Simply start typing into the password field. The backend will process your input on every keystroke and return an updated score, color code, entropy rating, and feedback list. Click the "👁️" icon to toggle password visibility.