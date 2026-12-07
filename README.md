
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1F3A,50:233B8E,100:17C3B2&height=220&section=header&text=RoamGuard%20AI&fontSize=55&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Intelligent%20Telecom%20Dispute%20Resolution&descAlignY=60" width="100%" alt="RoamGuard AI"/>

### 🛡️ Investigate with evidence. Resolve with confidence.

![Python](https://img.shields.io/badge/Python-3.13-233B8E?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-AI-17C3B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Live-FF6B6B?style=for-the-badge&logo=streamlit&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-21_Passed-2E8B57?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-3.1-F4B942?style=for-the-badge)

[![Live Demo](https://img.shields.io/badge/🚀_Launch_Live_Demo-0B1F3A?style=for-the-badge&logoColor=white)](https://roamguard-ai-chetan.streamlit.app/)

**AI Intelligence • Evidence Verification • Automated Resolution**

</div>

---

## 🌐 Overview

RoamGuard AI is an intelligent telecom billing agent designed to investigate unexpected international roaming charges, verify network usage records, calculate eligible waivers and generate customer resolutions.

It combines Google Gemini AI with deterministic billing rules to provide transparent and evidence-based decisions.

## 🎯 Problem Statement

Telecom support executives spend up to 20 minutes manually investigating international roaming billing disputes. RoamGuard AI aims to reduce this manual effort by automating complaint extraction, evidence verification, billing calculations and customer resolution.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🧠 AI Complaint Extraction | Understands customer complaints using Gemini AI |
| 📊 CDR Analysis | Verifies usage timestamps against roaming pack validity |
| 📍 Border Intelligence | Detects potential accidental border latching |
| 💳 Credit Adjustment | Calculates policy-based waivers and generates mock vouchers |
| 📩 Customer Resolution | Generates simulated SMS and email notifications |
| 🌍 Roaming Advisor | Recommends suitable international roaming packs |
| ✅ Pack Activation | Simulates activation with customer consent |
| 🛡️ Safe Failure | Escalates incomplete evidence for manual review |
| 🔒 Duplicate Protection | Prevents repeated credits within the active session |
| 📄 Investigation Reports | Provides downloadable investigation summaries |

---

## ⚙️ Agent Workflow

```mermaid
graph TD
    A[Customer Complaint] --> B[AI Extraction]
    B --> C[Retrieve Subscriber and Telecom Records]
    C --> D[CDR and Pack Verification]
    D --> E{Evidence Sufficient?}
    E -->|Yes| F[Billing Policy Evaluation]
    E -->|No| G[Manual Review - No Credit]
    F --> H[Calculate Eligible Waiver]
    H --> I[Mock Credit Voucher]
    I --> J[SMS and Email Resolution]
    J --> K[Preventive Pack Recommendation]

    style A fill:#0B1F3A,color:#fff
    style B fill:#233B8E,color:#fff
    style C fill:#233B8E,color:#fff
    style D fill:#233B8E,color:#fff
    style E fill:#F4B942,color:#000
    style F fill:#17C3B2,color:#000
    style G fill:#FF6B6B,color:#000
    style H fill:#17C3B2,color:#000
    style I fill:#17C3B2,color:#000
    style J fill:#0B1F3A,color:#fff
    style K fill:#0B1F3A,color:#fff
```

> AI understands the complaint, evidence determines the outcome, and billing policy controls the financial decision.

## 📊 Example Investigation

| Parameter | Result |
|---|---:|
| Disputed charges | ₹5,500 |
| Eligible credit | ₹4,000 |
| Remaining charges | ₹1,500 |
| Waiver rate | 72.7% |
| Decision | Partial waiver |

The agent identified incorrectly billed usage within an active roaming pack and calculated the eligible credit using the fictional billing policy.

## ⚖️ Billing Policy

| Investigation Finding | Waiver |
|---|---:|
| Incorrect billing within valid pack coverage | 100% |
| Corroborated accidental border roaming | 100% |
| Eligible first-time accidental roaming | 30% |
| Valid roaming charges | 0% |
| Missing or contradictory evidence | Manual review |

All financial calculations use integer paise to maintain monetary accuracy. The policy is fictional and intended for demonstration purposes.

---

## 🛠️ Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,sqlite,git,github&theme=dark" alt="Technology Stack"/>

</div>

| Technology | Purpose |
|---|---|
| Python | Agent orchestration and billing logic |
| Google Gemini | AI complaint extraction |
| Streamlit | Interactive dashboard |
| Pandas | Telecom data processing and display |
| SQLite | Mock credit ledger and duplicate protection |
| Requests | AI API communication |
| Pytest | Automated testing |
| Streamlit Cloud | Live deployment |

## 📁 Project Structure

```text
RoamGuard-AI/
├── .streamlit/
│   └── config.toml
├── tests/
│   ├── test_engine.py
│   ├── test_intelligence.py
│   └── test_workflow.py
├── app.py
├── data.py
├── engine.py
├── intelligence.py
├── workflow.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ChetanKalagarla/RoamGuard-AI.git
cd RoamGuard-AI
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure Gemini AI (Optional)

For Windows CMD:

```cmd
set "GEMINI_API_KEY=YOUR_API_KEY"
set "GEMINI_MODEL=gemini-3.1-flash-lite"
```

The application can also run without an API key using local rule-based extraction, which requires explicit account and line-item identifiers. Never commit API keys to GitHub.

### 4. Launch the application

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## 🧪 Testing & Safety

![Test Results](https://img.shields.io/badge/Automated_Tests-21%2F21_Passed-2E8B57?style=for-the-badge)

The application was tested using multiple synthetic telecom billing scenarios, including:

- Incorrect billing during active roaming packs
- Legitimate international roaming charges
- Accidental border latching
- Partial credit adjustments
- Duplicate credit requests
- Missing evidence
- AI provider failures

Run the automated tests:

```bash
python -m pytest -q
```

### 🛡️ Safe-Failure Case

When required CDR evidence is missing, the agent stops the credit adjustment and escalates the complaint for manual review instead of approving an incorrect waiver.

If the AI provider is unavailable, the application automatically switches to local extraction. Provider unit tests use simulated API responses.

## 🔐 Security & Limitations

- Only synthetic customer records are used.
- Credit adjustments, SMS, emails and pack activations are simulated.
- AI cannot override verified evidence or billing policies.
- API credentials are stored separately from source code.
- Credit history and duplicate protection are session-scoped.
- The application is a demonstration prototype, not a production telecom billing system.

---

## 🌍 Live Demonstration

**Live Application:**  
https://roamguard-ai-chetan.streamlit.app/

**Source Code:**  
https://github.com/ChetanKalagarla/RoamGuard-AI

---

<div align="center">

## 👨‍💻 Developed by Chetan Kalagarla

[![GitHub](https://img.shields.io/badge/GitHub-ChetanKalagarla-0B1F3A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ChetanKalagarla)

**AI • Telecom Intelligence • Responsible Automation**

⭐ If you find this project useful, consider giving it a star!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1F3A,50:233B8E,100:17C3B2&height=110&section=footer" width="100%"/>

</div>
