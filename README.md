
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1F3A,50:233B8E,100:17C3B2&height=200&section=header&text=RoamGuard%20AI&fontSize=55&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Intelligent%20Telecom%20Dispute%20Resolution&descAlignY=60"/>

**Investigate with evidence. Resolve with confidence.**

![Python](https://img.shields.io/badge/Python-3.13-233B8E?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-AI-17C3B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Live-FF6B6B?style=for-the-badge&logo=streamlit&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-21_Passed-2E8B57?style=for-the-badge)

[![Live Demo](https://img.shields.io/badge/Launch_Live_Demo-F4B942?style=for-the-badge&logo=rocket&logoColor=black)](https://roamguard-ai-chetan.streamlit.app/)

</div>

## 🌐 Overview

RoamGuard AI is an intelligent telecom billing agent that investigates unexpected international roaming charges, reconciles network usage records, calculates eligible waivers and generates customer resolutions.

## ✨ Key Features

- 🧠 Gemini-powered complaint extraction
- 📊 CDR and roaming pack validity analysis
- 📍 Accidental border latching detection
- 💳 Automated policy-based credit adjustments
- 📩 Simulated SMS and email notifications
- 🌍 Intelligent roaming pack recommendations
- 🛡️ Safe failure and duplicate credit prevention

## ⚙️ Agent Workflow

```mermaid
graph TD
    A[Customer Complaint] --> B[AI Extraction]
    B --> C[Retrieve Telecom Evidence]
    C --> D[CDR and Pack Verification]
    D --> E[Policy Evaluation]
    E --> F[Credit and Resolution]
    F --> G[Preventive Pack Recommendation]

    style A fill:#0B1F3A,color:#fff
    style B fill:#233B8E,color:#fff
    style E fill:#F4B942,color:#000
    style F fill:#17C3B2,color:#000
    style G fill:#0B1F3A,color:#fff
```

## 🚀 Run Locally

```bash
git clone https://github.com/ChetanKalagarla/RoamGuard-AI.git
cd RoamGuard-AI
pip install -r requirements.txt
python -m streamlit run app.py
```

For AI extraction, configure `GEMINI_API_KEY` and set `GEMINI_MODEL` to `gemini-3.1-flash-lite`.

## 🧪 Testing & Safety

**21 automated tests passed**, covering billing accuracy, pack validity, border latching, duplicate credits and provider failures.

```bash
python -m pytest -q
```

Missing evidence triggers manual review without issuing credit. AI provider failures activate local fallback.

> All telecom records, financial transactions, notifications and pack activations are simulated. The credit ledger is session-scoped. No real customer data is used.

---

<div align="center">

### Developed by Chetan Kalagarla

**AI • Telecom Intelligence • Responsible Automation**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1F3A,50:233B8E,100:17C3B2&height=100&section=footer"/>

</div>
