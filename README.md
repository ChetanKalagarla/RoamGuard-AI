
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1F3A,50:233B8E,100:17C3B2&height=200&section=header&text=RoamGuard%20AI&fontSize=55&fontColor=FFFFFF&fontAlignY=38&desc=Intelligent%20Telecom%20Dispute%20Resolution&descAlignY=60" width="100%"/>

**Investigate with evidence. Resolve with confidence.**

![Python](https://img.shields.io/badge/Python-3.13-233B8E?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-AI-17C3B2?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Live-FF6B6B?style=for-the-badge&logo=streamlit)
![Tests](https://img.shields.io/badge/Tests-21_Passed-2E8B57?style=for-the-badge)

[![Live Demo](https://img.shields.io/badge/Launch_Live_Demo-F4B942?style=for-the-badge)](https://roamguard-ai-chetan.streamlit.app/)

</div>

---

## 🌐 1. What the Agent Does

RoamGuard AI is an AI-powered telecom billing agent developed to investigate unexpected international roaming charges and reduce the manual work of customer support executives.

### Input

- Customer complaint
- Mobile number
- Disputed bill month
- Customer travel dates

### How It Works

1. Uses Google Gemini AI to extract complaint details.
2. Retrieves mock subscriber records, roaming activation history, pack validity and Call Detail Records (CDRs).
3. Verifies usage timestamps and detects potential accidental border latching.
4. Applies billing policy rules and calculates eligible credit adjustments.
5. Generates an investigation report, mock credit voucher and customer resolution messages.
6. Recommends suitable roaming packs to prevent future billing disputes.

### Example Output

| Parameter | Result |
|---|---:|
| Disputed charges | ₹5,500 |
| Eligible credit | ₹4,000 |
| Remaining charges | ₹1,500 |
| Waiver rate | 72.7% |
| Decision | Partial waiver |

---

## 🚀 2. How to Run the Agent

### Clone the repository

```bash
git clone https://github.com/ChetanKalagarla/RoamGuard-AI.git
cd RoamGuard-AI
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure Gemini AI (Optional)

For Windows CMD:

```cmd
set "GEMINI_API_KEY=YOUR_API_KEY"
set "GEMINI_MODEL=gemini-3.1-flash-lite"
```

Without an API key, the application uses local rule-based extraction with explicit account and line-item identifiers. Never commit API keys to GitHub.

### Run the application

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

**Live Demo:** https://roamguard-ai-chetan.streamlit.app/

---

## 🧪 3. How the Agent Was Tested

I tested the agent using synthetic telecom billing scenarios and automated tests with Pytest.

| Test Case | Expected Result |
|---|---|
| Incorrect billing within active pack | Eligible waiver |
| Legitimate roaming charges | No waiver |
| Accidental border latching | Policy-based waiver |
| Mixed billing charges | Partial waiver |
| Duplicate credit request | Transaction blocked within session |
| Missing CDR evidence | Manual review |
| AI provider failure | Local extraction fallback |

### Automated Test Results

**21 out of 21 tests passed successfully.**

```bash
python -m pytest -q
```

### Safe-Failure Case

When required CDR evidence is missing, the agent stops the credit adjustment and requests manual review instead of approving an incorrect refund.

> All customer records, credit adjustments, notifications and roaming pack activations are simulated. The credit ledger is session-scoped, and billing decisions follow a fictional demonstration policy.

---

<div align="center">

**Developed by Chetan Kalagarla**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1F3A,50:233B8E,100:17C3B2&height=100&section=footer" width="100%"/>

</div>
