# 🛡️ PassGuard – Password Strength Checker

PassGuard is a beginner-friendly Python command-line application that evaluates password strength based on length and character variety. It provides a security score and personalized suggestions to help users create stronger passwords.

The project demonstrates fundamental Python programming concepts while introducing basic password security principles.

## ✨ Features

- **Password Length Analysis:** Evaluates passwords based on their character count.
- **Character Variety Detection:** Checks for lowercase letters, uppercase letters, numbers, and special symbols.
- **Strength Classification:** Categorizes passwords as Weak, Medium, or Strong.
- **Security Scoring:** Calculates a score out of 7 points.
- **Improvement Suggestions:** Identifies missing password requirements and recommends improvements.
- **Hidden Password Input:** Uses Python's `getpass` module to hide passwords while typing.
- **Privacy Focused:** Does not print or save the password entered by the user.

## 🛠️ Technologies Used

- Python 3
- getpass (built-in Python module)
- Python string methods
- Conditional statements
- Functions and loops

No external Python packages are required.

## 📊 Password Scoring System

PassGuard uses a maximum score of 7 points.

| Criteria | Points |
|---|---:|
| Length of 8–11 characters | 1 |
| Length of 12–15 characters | 2 |
| Length of 16 or more characters | 3 |
| Contains lowercase letters | 1 |
| Contains uppercase letters | 1 |
| Contains numbers | 1 |
| Contains special symbols | 1 |

### Strength Classification

| Score | Classification |
|---|---|
| 0–2 | Weak |
| 3–4 | Medium |
| 5–7 | Strong |

*Note: This is a basic educational scoring system, not a professional password security assessment.*

## 📁 Project Structure

```text
PassGuard/
│
├── passguard.py
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/PassGuard.git
```

### 2. Navigate to the project directory

```bash
cd PassGuard
```

### 3. Create a virtual environment (optional)

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Run the application

```bash
python passguard.py
```

No additional dependencies or pip installations are needed.

## 💻 Example Usage

```text
==========================================
             PASSGUARD
       Password Strength Checker
==========================================

Enter your password: ********

------------------------------------------
Password Strength : Strong
Security Score    : 7/7
------------------------------------------

Your password meets all the basic checks!

==========================================
       Password evaluation complete.
==========================================
```

## 🔒 Security and Privacy

- Passwords are entered using `getpass`, preventing them from being displayed during normal terminal input.
- Passwords are not stored in files or databases.
- Only the evaluation score and improvement suggestions are displayed.
- Users should test the application using sample passwords rather than their actual personal passwords.

**Important:** PassGuard is an educational password strength checker. It does not check databases of leaked passwords, detect all predictable password patterns, or guarantee that a password is secure.

## ⚖️ Ethical Considerations

This project runs locally on the user's own machine and does not scan, attack, or access external systems.

Scanning or attacking systems without ownership or explicit authorization is illegal and unethical. Always follow responsible cybersecurity practices and test only systems you own or have permission to assess.

## 🎓 Learning Outcomes

Through this project, I practised:

- Python functions and modular programming.
- String manipulation and character checking.
- Conditional statements and logical operators.
- List handling and loops.
- Secure input handling with `getpass`.
- Basic password security concepts.
- Git and GitHub project management.

## 🚀 Future Improvements

- Add common-password detection using a local wordlist.
- Integrate a privacy-preserving breached-password check.
- Improve password predictability detection.
- Add a graphical user interface.
- Generate more detailed password security reports.

## 👨‍💻 Author

**Sumit Thapaliya**

Beginner Cybersecurity Project | SkillMe Remote Cybersecurity Internship

---

⭐ If you find this project useful, consider giving the repository a star.