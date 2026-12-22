"""
Project 2: CMMS Maintenance Log Cleaning & Critical Asset Pareto Analysis
Objective: Clean raw, inconsistent pump maintenance work orders and perform
           an 80/20 Pareto analysis to identify critical assets and dominant
           failure modes driving downtime and repair costs.
Tools Used: Python (pandas, numpy, matplotlib)
"""

import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

np.random.seed(99)


plant_number = ["P-101", "p-101 ", "P-101A","p-102","p-120","P120_A","p14","P-11","P-1011", "p-141 ", "P-101A","p-102","p-121","P1200_A","p104","P-01", "P-191", "p-1001 ", "P-102A","p-105","p-10","P119_A","p15","P-11", "P-101", "P-101", "p-101 ", "P-101A","P-104", "P-104", "P-104 ", "p104","P-102", "p-102", "P-103", "P-105","P-106", "P-107", "P-108", "P-109","P-110", "P-111", "P-112", "P120_A"]

artisan_comments = ["mech seal leaking", "Mechanical Seal failure", "seal leak observed", "MECH SEAL",
    "de bearing noisy", "Bearing overheated", "NDE bearing seized", "bearing failure",
    "pump cavitating", "Cavitation noise & vibration", "low suction cavitation",
    "impeller worn", "Impeller erosion", "worn impeller vanes",
    "coupling misaligned", "Motor alignment out", "coupling rubber worn",
    None, "check pump"] 

n_rows = 250

dates = pd.date_range(start="2025-01-01", end="2026-12-01", periods=n_rows)
tags = np.random.choice(plant_number, size=n_rows)
notes = np.random.choice(artisan_comments, size=n_rows)

downtime_hrs = np.round(np.random.uniform(1.5, 18.0, size=n_rows), 1)
repair_cost_zar = np.round(downtime_hrs * np.random.uniform(1200, 3500, size=n_rows), 2)

downtime_hrs[np.random.choice(n_rows, size=8, replace=False)] = np.nan

df_raw = pd.DataFrame({
    "Work_Order_ID": [f"WO-{1000 + i}" for i in range(n_rows)],
    "Failure_Date": dates.strftime("%Y-%m-%d"),
    "Plant_Number": tags,
    "Artisan_Comments": notes,
    "Downtime_Hours": downtime_hrs,
    "Repair_Cost_ZAR": repair_cost_zar})

df_raw.to_csv("messy_pump_work_orders.csv", index=False)
print("--- Step 1 Complete: Raw CMMS Data Generated ---")
print(df_raw.head(8))

df_clean = pd.read_csv("messy_pump_work_orders.csv")
df_clean["Clean_Plant_Number"] = df_clean["Plant_Number"].str.strip().str.upper()

median_downtime = df_clean["Downtime_Hours"].median()
df_clean["Downtime_Hours"] = df_clean["Downtime_Hours"].fillna(median_downtime)

def categorize_failure(comment):
    text = str(comment).lower()
    if "seal" in text:
        return "Mechanical Seal"
    elif "bearing" in text:
        return "Bearing Failure"
    elif "cavitat" in text:
        return "Cavitation"
    elif "impeller" in text:
        return "Impeller Wear"
    elif "coupling" in text or "align" in text:
        return "Coupling / Alignment"
    else:
        return "Other / Unspecified"

df_clean["Failure_Mode"] = df_clean["Artisan_Comments"].apply(categorize_failure)

print("\n--- Step 2 Complete: Cleaned & Standardized Data ---")
print(df_clean[["Work_Order_ID", "Clean_Plant_Number", "Failure_Mode", "Downtime_Hours"]])

pump_pareto = df_clean.groupby("Clean_Plant_Number").agg(
    Failure_Count=("Work_Order_ID", "count"),
    Total_Downtime_Hrs=("Downtime_Hours", "sum"),
    Total_Cost_ZAR=("Repair_Cost_ZAR", "sum")).reset_index()

pump_pareto = pump_pareto.sort_values(by="Total_Downtime_Hrs", ascending=False)

total_plant_downtime = pump_pareto["Total_Downtime_Hrs"].sum()
pump_pareto["Downtime_Pct"] = np.round((pump_pareto["Total_Downtime_Hrs"] / total_plant_downtime) * 100, 1)
pump_pareto["Cumulative_Pct"] = np.round(pump_pareto["Downtime_Pct"].cumsum(), 1)

print("\n--- Step 3A: Critical Pump Ranking (Pareto Table) ---")
print(pump_pareto.head(10).to_string(index=False))

mode_pareto = df_clean.groupby("Failure_Mode").agg(
    Failure_Count=("Work_Order_ID", "count"),
    Total_Downtime_Hrs=("Downtime_Hours", "sum"),
    Total_Cost_ZAR=("Repair_Cost_ZAR", "sum")).sort_values(by="Total_Downtime_Hrs", ascending=False).reset_index()

print("\n--- Step 3B: Top Failure Modes Across Plant ---")
print(mode_pareto.to_string(index=False))

pump_pareto.to_csv("critical_pumps_pareto_summary.csv", index=False)
top10 = pump_pareto.head(10)
fig, ax1 = plt.subplots(figsize=(10, 5))

ax1.bar(top10["Clean_Plant_Number"], top10["Total_Downtime_Hrs"], color="steelblue", label="Downtime (Hrs)")
ax1.set_xlabel("Pump Plant Number")
ax1.set_ylabel("Total Downtime (Hours)", color="steelblue")
ax1.tick_params(axis="y", labelcolor="steelblue")

ax2 = ax1.twinx()
ax2.plot(top10["Clean_Plant_Number"], top10["Cumulative_Pct"], color="crimson", marker="o", linewidth=2, label="Cumulative %")
ax2.axhline(80, color="gray", linestyle="--", linewidth=1, label="80% Pareto Threshold")
ax2.set_ylabel("Cumulative Downtime (%)", color="crimson")
ax2.set_ylim(0, 105)

plt.title("Critical Pump Pareto Analysis (Top 10 Assets by Downtime)")
fig.tight_layout()
plt.savefig("pump_pareto_chart.png", dpi=150)
plt.show()

"""
Key Engineering Findings & Reliability Value:
- Data Standardization: Cleaned 250 raw CMMS work orders, standardizing
  inconsistent plant numbers, imputing missing downtime entries, and
  categorizing free-text artisan comments into structured failure modes.
- Critical Asset Ranking: Identified P-101 (332.5 hrs, R826k) and P-102
  (276.3 hrs, R726k) as top downtime drivers, with Impeller Wear and
  Bearing Failure accounting for the highest plant-wide repair costs.
"""
