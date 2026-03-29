# DNS TXT Miner

A Python-based tool to extract and analyze DNS TXT records from any domain.

This project is useful for identifying SPF records, verification tokens, and other publicly available TXT data that may assist in security research and DNS analysis.

---

## 🔹 Features

- Extract TXT records from any domain
- Accepts user input or command-line arguments
- Saves results to a file (`output.txt`)
- Simple and lightweight implementation

---

## 🔹 Project Structure
dns_txt_miner/
│
├── miner.py
├── output.txt
├── README.md
└── images/

---

## How It Works

1. Takes a domain as input  
2. Queries DNS TXT records  
3. Displays results in terminal  
4. Saves results in `output.txt`  

---

## How to Run

### Option 1: User Input
```bash
python miner.py
```
Then enter a domain when prompted.

### Option 2: Command Line argument
```bash
python miner.py google.com
```
### Example Output
```bash
[+] TXT Records for google.com:

- v=spf1 include:_spf.google.com ~all
- google-site-verification=example123
```
### 🔹 Tech Stack

Python
dnspython

### 🔹 Use Cases

-DNS analysis
-Security research
-SPF record inspection
-Identifying exposed TXT data

### 🔹 Important Notes

-This tool only queries publicly available DNS records
-Safe for educational and research purposes
-Do not use for unauthorized or malicious activities

### 🔹 Future Improvements

-Subdomain scanning
-Detection of sensitive data (tokens, keys)
-JSON output support
-Multi-threading for faster scanning

### 🔹 Author

Tanushka Kumbhar
