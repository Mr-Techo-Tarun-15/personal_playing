import random
from visuals.l_m_d_image import diagnostic_3_visual
from .common_functions import ok_from_visual_colors

def launch_mechanism_diagnostics() -> list[tuple[str, str, str]]:
    output_sequence: list[tuple[str, str, str]] = [
        ("Running Launch Mechanism Diagnostics...", "", "white")
    ]
    
    charging_percent: int = random.randint(90, 100)  # Truly by chance (78, 100)
    tank_to_weapon_score: int = random.randint(8,10) # Truly by chance (0, 100)
    loading_belt_score: int = random.randint(9, 10)  # Truly by chance (0, 100)

    if charging_percent > 90 and charging_percent <= 100:
        output_sequence.append(("Mechanism Integrity:", f"{charging_percent}% [ Nominal ]", "green"))
    elif charging_percent > 80 and charging_percent <= 90:
        output_sequence.append(("Mechanism Integrity:", f"{charging_percent}% [ Warning ]", "yellow"))
    else:
        output_sequence.append(("Mechanism Integrity:", f"{charging_percent}% [ Critical ]", "red"))
    
    if tank_to_weapon_score > 8 and tank_to_weapon_score <= 10:
        output_sequence.append(("Tank-Weapon Connection:", f"{tank_to_weapon_score}/10 [ Nominal ]", "green"))
    elif tank_to_weapon_score > 4 and tank_to_weapon_score <= 8:
        output_sequence.append(("Tank-Weapon Connection:", f"{tank_to_weapon_score}/10 [ Warning ]", "yellow"))
    else:
        output_sequence.append(("Tank-Weapon Connection:", f"{tank_to_weapon_score}/10 [ Critical ]", "red"))
        
    if loading_belt_score >= 9 and loading_belt_score <= 10:
        output_sequence.append(("Loading Belt Score:", f"{loading_belt_score}/10 [ Nominal ]", "green"))
    elif loading_belt_score > 4 and loading_belt_score < 9:
        output_sequence.append(("Loading Belt Score:", f"{loading_belt_score}/10 [ Hazard ]", "yellow"))
    else:
        output_sequence.append(("Loading Belt Score:", f"{loading_belt_score}/10 [ Critical ]", "red"))
        
    ok_message = ok_from_visual_colors([color for _, _, color in output_sequence[1:]])
    diagnostic_3_visual.format_visual((tank_to_weapon_score, loading_belt_score, charging_percent, ok_message))
        
    return output_sequence

