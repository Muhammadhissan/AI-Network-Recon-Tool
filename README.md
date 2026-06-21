# 🛡️ AI-Network-Recon-Tool

An AI-powered network reconnaissance tool that combines **Nmap** scanning with **Groq's LLM API** (Llama 3.1) to automatically detect open ports/services and explain the results in plain, beginner-friendly language — including flagging potential security risks.

Built as part of an **Advanced Cybersecurity Internship at infrix**.

![Status](https://img.shields.io/badge/status-active-brightgreen)
![Python](https://img.shields.io/badge/python-3.14-blue)
![License](https://img.shields.io/badge/license-MIT-yellow)

---

## 🔍 What it does

1. User enters a target IP or domain into a custom desktop GUI
2. **Nmap** scans the target for open ports, running services, and version info
3. The structured scan results are sent to an **AI model (Groq/Llama 3.1)**
4. The AI returns a plain-language summary and flags any risky/outdated services
5. Users can ask follow-up questions about the results, like a security assistant

---

## ✨ Features

- 🖥️ Custom dark-themed GUI built with Python's Tkinter — no terminal knowledge required
- ⚡ Multi-threaded scanning so the interface stays responsive
- 🤖 AI-generated, beginner-friendly security explanations
- 💬 Follow-up Q&A on scan results
- 🔒 Tested only against authorized targets (e.g. `scanme.nmap.org`, `testphp.vulnweb.com`)

---

## 🛠️ Tech Stack

| Component | Tool/Library |
|---|---|
| Scanning engine | Nmap + `python-nmap` |
| AI integration | Groq API (Llama 3.1) |
| Interface | Python Tkinter |
| Language | Python 3.14 |

---

## 🚀 Getting Started

### Prerequisites
- [Python 3.11+](https://www.python.org/downloads/)
- [Nmap](https://nmap.org/download.html)
- A free [Groq API key](https://console.groq.com)

### Installation

```bash
git clone https://github.com/Muhammadhissan/AI-Network-Recon-Tool.git
cd AI-Network-Recon-Tool
pip install python-nmap groq
```

Set your Groq API key as an environment variable named `GROQ_API_KEY`.

### Run the app

```bash
python app.py
```

---

## ⚠️ Disclaimer

This tool is for **educational and authorized security testing only**. Only scan systems you own or have explicit permission to test (e.g. lab environments, CTF platforms, or sites with a published Vulnerability Disclosure Program). Unauthorized scanning of third-party systems is illegal.

---

## 👤 Author

**Muhammad Hissan Khan**
B.Sc. Cybersecurity, PAF-IAST | Advanced Cybersecurity Intern, infrix
[LinkedIn](https://linkedin.com/in/your-profile) · [GitHub](https://github.com/Muhammadhissan)
