import random
from visuals.p_s_d_image import diagnostic_4_visual
from .common_functions import ok_from_visual_colors

def power_systems_diagnostics() -> list[tuple[str, str, str]]:
    output_sequence: list[tuple[str, str, str]] = [
        ("Running Power Systems Diagnostics...", "", "white")   
    ]
    
    electrical_output_kWh: int = random.randint(79, 100) # Truly by chance (30, 100)
    stability_percentage: int = random.randint(90, 100)  # Truly by chance (70, 100)
    core_stability_score: int = random.randint(60, 100)  # Truly by chance (90, 100)
    
    if electrical_output_kWh >= 80 and electrical_output_kWh <= 100:
        output_sequence.append(("Electrical Output (kWh):", f"{electrical_output_kWh} kWh [ Nominal ]", "green"))
    elif electrical_output_kWh >= 60 and electrical_output_kWh < 80:
        output_sequence.append(("Electrical Output (kWh):", f"{electrical_output_kWh} kWh [ Warning ]", "yellow"))
    else:
        output_sequence.append(("BATTERY HAS BEEN COMPROMISED!", f"{electrical_output_kWh} kWh [ Critical ]", "red"))
        
    if stability_percentage > 90 and stability_percentage <= 100:
        output_sequence.append(("Electrical Output (kWh):", f"{electrical_output_kWh}% [ Nominal ]", "green"))
    elif stability_percentage > 70 and stability_percentage <= 90:
        output_sequence.append(("Electrical Output (kWh):", f"{electrical_output_kWh}% [ Hazard ]", "yellow"))
    else:
        output_sequence.append(("Electrical Output (kWh):", f"{electrical_output_kWh}% [ Critical ]", "red"))
        
    if core_stability_score >= 97 and core_stability_score <= 100:
        output_sequence.append(("Core Stability Score:", f"{electrical_output_kWh}/100 [ Nominal ]", "green"))
    elif core_stability_score >= 94 and core_stability_score < 97:
        output_sequence.append(("Core Stability Score:", f"{electrical_output_kWh}/100 [ Hazard ]", "yellow"))
    else:
        output_sequence.append(("Core Stability Score:", f"{electrical_output_kWh}/100 [ Critical ]", "red"))
    
    ok_message = ok_from_visual_colors([color for _, _, color in output_sequence[1:]])
    
    diagnostic_4_visual.format_visual((ok_message, core_stability_score, electrical_output_kWh, stability_percentage))
    
    return output_sequence
    