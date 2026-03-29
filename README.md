# py-secure-pass
"A Python-based tool for password entropy analysis and leak detection using K-Anonymity."
# 🛡️ PySecure-Vault: Password Intelligence Toolkit

A Python-based security tool designed for **GSoC 2026**. This project evaluates credential strength and identifies potential data breaches using industry-standard privacy protocols.

## 🚀 Key Features
* **Leak Detection:** Uses the 'Have I Been Pwned' API with **K-Anonymity** (SHA-1 hashing) to check for breaches without exposing the password.
* **Entropy Analysis:** Calculates strength based on length and character diversity using Regular Expressions.
* **Symmetric Encryption:** Demonstrates data protection using a Caesar Cipher.

## 💻 Installation & Usage
1. Clone the repo: `git clone https://github.com/YOUR_USERNAME/py-secure-vault.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the tool: `python main.py`

## 🛠️ Built With
* **Python 3.x**
* **Requests Library** (API integration)
* **Hashlib** (Security hashing)

---
**Author:** [Your Name]  
**University:** [Your University Name], BCA 1st Year  
**GSoC Organization Target:** OWASP / The Honeynet Project
