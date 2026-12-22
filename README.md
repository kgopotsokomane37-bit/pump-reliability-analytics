# pump-reliability-analytics
Python tools for centrifugal pump datasheet verification, failure log analysis, and reliability engineering.
# Pump Reliability & Hydraulic Analytics (Python)

A collection of Python tools built to bridge mechanical pump engineering and data-driven reliability analysis.

## Project 1: Automated Pump Hydraulic & Reliability Screening (`pump_data_verification.py`)
* **Objective:** Automates the verification of centrifugal pump datasheet parameters (hydraulic efficiency, impeller tip speed, head coefficient, and specific speed).
* **Reliability Impact:** Flags 2-pole/4-pole motor mismatches and off-design sizing before installation to prevent cavitation, high radial loads, and premature mechanical seal or bearing failure.

## Project 2: CMMS Maintenance Log Cleaning & Critical Asset Pareto Analysis (`CMMS_log_cleaning_Critical_Asset_Pareto_Analysis.py`)
* **Objective:** Cleans and standardizes 250 raw CMMS pump work orders (`pandas`, `numpy`), imputes missing downtime entries, and maps free-text artisan notes into structured failure modes.
* **Reliability Impact:** Ranks critical assets and dominant failure mechanisms using an 80/20 Pareto analysis (`matplotlib`), identifying high-downtime pumps (`P-101`, `P-102`) and recurring impeller/bearing failures for targeted Root Cause Analysis (RCA).

![Critical Pump Pareto Analysis](pump_pareto_chart.png)
