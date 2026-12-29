# 🌱 BioGraud AI — Soil-Based Pesticide & Organic Farming Advisor

**VTU 2025 Scheme Community Project (`1BCP308`)**  
**Institution:** Sri Siddhartha School of Engineering (SSSE), Tumakuru  
**Departments:** Data Science (DS) & Information Science (IS)  
**Team Members:** Chethana D (`1HM25DS005` - Team Lead), Chandana G (`1HM25DS004`), Deepak M (`1HM25IS005`), Umesh S (`1HM25IS026`)

## Overview
BioGraud AI is a decision-support web application designed to help small and marginal farmers in Tumakuru district translate Soil Health Card parameters (`pH`, `Organic Carbon %`, `EC`, `N`, `P`, `K`) and crop-pest conditions into actionable organic soil amendments, bio-pesticide alternatives, and threshold-gated chemical safety guidelines.

## Field Validation (December 28, 2026)
The recommendation rules and thresholds in this prototype were validated through field visits in Hirehalli, Tumakuru:
- **ICAR-Krishi Vigyan Kendra (KVK), Hirehalli:** Integrated Pest Management (IPM) workflows and Economic Threshold Levels (ETL).
- **Department of Horticulture Testing Lab, Hirehalli:** Soil and water parameter analysis (`pH`, `EC`, `Organic Carbon`).
- **Organic Pesticide Making & Packing Unit, Hirehalli:** Standardized organic input formulations and field application dosages.

## How to Run Locally
1. Clone this repository:
   ```bash
   git clone https://github.com<your-username>/biograud-ai-soil-advisor.git
   cd biograud-ai-soil-advisor
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Launch the Streamlit app:
   ```bash
   streamlit run app.py
   ```
