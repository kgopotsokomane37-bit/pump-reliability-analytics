"""
Project 1: Automated Pump Hydraulic & Reliability Screening
Objective: Verify pump datasheet parameters (efficiency, tip speed,
           head coefficient, and specific speed) using Python to flag
           out-of-specification hydraulic conditions and prevent early failure.
Tools Used: Python (math module, conditional diagnostics)
"""

import math

def verify_pump_data(Q_m3h, H_total, P_shaft_kW, N_rpm, Impeller_D_mm, Stages, rho=1000):
    g =9.81
    Q_m3s= Q_m3h/3600
    Impeller_D_m= Impeller_D_mm /1000
    
    eta_pct=((rho*g*Q_m3s*H_total)/(P_shaft_kW*1000))*100
    u2=((math.pi*Impeller_D_m*N_rpm)/60)
    H_stage = H_total/Stages
    psi= ((g*H_stage)/u2**2)
    Ns=((N_rpm*math.sqrt(Q_m3s))/(H_stage**0.75))
    
    status1= "Pass" if 50<= eta_pct <=88 else "warning"
    status2= "Pass" if 15<= u2 <= 40 else "warning"
    status3= "Pass" if 0.4<= psi <= 0.65 else "warning"
    status4= "Pass" if 10<= Ns <= 80 else "warning"
    
    print(f"1.Efficiency:{eta_pct:.1f}% [{status1}]")
    print(f"2.Tip Speed (u2):{u2:.2f} m/s [{status2}]")
    print(f"3.Head Coeff (psi):{psi:.2f} [{status3}]")
    print(f"4.Specific Speed:{Ns:.1f} [{status4}]")
    
    if "warning" in [status1,status2,status3,status4]:
        print("\n--- Diagnostic Hints ---")
    if u2 > 40 and psi < 0.40:
        print("-> Check N_rpm (2-pole vs 4-pole) or Impeller_D_mm: tip speed is too high for this head.")
    elif 15 <= u2 <= 40 and (psi < 0.40 or psi > 0.65):
        print("-> Tip speed is healthy, so check H_total or Stages.")
    if eta_pct < 50 or eta_pct > 88:
        print("-> Check P_shaft_kw, Q_m3h, H_total, or fluid density (rho).")
    if Ns < 10 or Ns > 80:
        print("-> Check Q_m3h units (L/s vs m3/h), Stages, or confirm if impeller is mixed/axial flow.")

    
verify_pump_data(Q_m3h=234, H_total=70, P_shaft_kW=73, N_rpm=2900, Impeller_D_mm=381, Stages=2)

"""
Key Engineering Findings & Reliability Value:
- Automated Screening: Validates hydraulic efficiency (50-88%), impeller
  tip speed (15-40 m/s), head coefficient (0.40-0.65), and specific
  speed (10-80) in seconds.
- Diagnostic Hints: Flags mismatched speed/impeller sizing (e.g., 2-pole
  vs 4-pole motor errors) before installation, reducing cavitation,
  excessive radial load, and premature seal/bearing failures.
"""
