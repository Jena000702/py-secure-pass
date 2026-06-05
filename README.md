# 🛡️ PySecurePass

PySecurePass is an open-source Python security utility designed to bridge the gap between user authentication and high-level cryptographic awareness. Engineered originally as a technical framework for the open-source community, this toolkit offers a multi-layered password auditing engine focusing on user privacy.

## 🚀 Key Technical Features

### 1. Privacy-Preserving Leak Detection (K-Anonymity)
The application verifies whether a credential has been exposed in historic data breaches without exposing the plaintext password to the external network. 
* **Methodology:** The local machine hashes the input string using the **SHA-1** algorithm.
* **Zero-Knowledge Architecture:** Only the first 5 characters of the hex digest prefix are dispatched to the *Have I Been Pwned* API. 
* **Local Auditing:** The API returns a matching list of leaked hash suffixes, allowing PySecurePass to conduct a secure, 100% private local comparison.

### 2. Information Theory Strength Analysis
Replaces generic, character-counting loops with mathematical evaluation using Shannon Entropy rules:
$$E = L \times \log_2(R)$$
Where $L$ represents string length and $R$ represents the evaluated size of the character pool (lowercase, uppercase, digits, and special characters isolated via Python's `re` module).

### 3. Symmetric Cryptographic Demonstration
Includes a modular implementation of a shift-based substitution cipher ($C = (P + K) \pmod N$) acting as a functional learning resource to demonstrate local security standards for data at rest.

---

## 🛠️ Installation & Execution

### Prerequisites
* Python 3.8 or higher
* `requests` library for secure API handshakes

### Step-by-Step Setup

1. **Clone the Repository:**
```bash
   git clone [https://github.com/Jena000702/py-secure-pass.git](https://github.com/Jena000702/py-secure-pass.git)
   cd py-secure-pass
   pip install requests
   python main.py
   python -m unittest discover tests
