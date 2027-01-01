# Notarius-SI — Open-Source Legal, Notarial & Tax Assistant for Uzbekistan

**Notarius-SI** is an open-source legal-tech toolkit and AI-assisted platform designed to automate notarial fee calculations, tax compliance checks, and legal due diligence workflows in Uzbekistan.

Built by a practicing notarial specialist with nearly 10 years of experience in the private notarial sector (since 2017) and academic degrees in **Law, Economics, and Taxation**.

## 🚀 Features (v0.2.0)
- **Notarial Fee & State Duty Calculator (`calculator.py`):** Estimates state duties based on Uzbekistan's Base Calculation Value (BHM / BRV) for powers of attorney and real estate agreements.
- **Tax Compliance Estimator (`tax_calculator.py`):** Calculates personal income tax for real estate sales (36-month rule) and gift agreements (*Hadya shartnomasi*).
- **Legal Due Diligence Checklists (`checklist.py`):** Structured verification steps for real estate buyers and notarial document preparation.
- **Telegram Bot Interface (`bot.py`):** Ready-to-deploy `aiogram` bot providing instant access to calculators and checklists.
- **Automated Testing (`test_calculator.py`):** Unit test suite automatically verified via GitHub Actions CI.

## 🛠 Quick Start

### 1. Clone and Run CLI
```bash
git clone [https://github.com/jaxauzuz123-svg/Notarius-SI.git](https://github.com/jaxauzuz123-svg/Notarius-SI.git)
cd Notarius-SI
python main.py
