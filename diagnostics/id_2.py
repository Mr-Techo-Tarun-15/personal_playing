import random
from visuals.w_s_i_d_image import diagnostic_2_visual
from .common_functions import ok_from_visual_colors


def weapon_systems_integrity_diagnostics() -> list[tuple[str, str, str]]:
    output_sequence: list[tuple[str, str, str]] = [
        ("Running Weapon Systems Integrity Diagnostics...", "", "white")
    ]
    
    integrity_percent: int = random.randint(90, 100)    # Truly by chance (78, 100)
    firing_readiness_score: int = random.randint(9, 10) # Truly by chance (0, 10)
    target_locked: int = random.randint(90,100)         # Truly by chance (78, 100)
    
    if integrity_percent > 90 and integrity_percent <= 100:
        output_sequence.append(("Weapon Unit Integrity:", f"{integrity_percent}% [ Nominal ]", "green"))
    elif integrity_percent > 80 and integrity_percent <= 90:
        output_sequence.append(("Weapon Unit Integrity:", f"{integrity_percent}% [ Warning ]", "yellow"))
    else:
        output_sequence.append(("Weapon Unit Integrity:", f"{integrity_percent}% [ Critical ]", "red"))
        
    if firing_readiness_score > 9 and firing_readiness_score <= 10:
        output_sequence.append(("Weapon Readiness Score:", f"{firing_readiness_score}/10 [ Nominal ]", "green"))
    elif firing_readiness_score > 5 and firing_readiness_score <= 9:
        output_sequence.append(("Weapon Readiness Score:", f"{firing_readiness_score}/10 [ Warning ]", "yellow"))
    else:
        output_sequence.append(("Weapon Readiness Score:", f"{firing_readiness_score}/10 [ Critical ]", "red"))
    
    if target_locked > 90 and target_locked <= 100:
        output_sequence.append(("Target Locked Score:", f"{target_locked}/100 [ Nominal ]", "green"))
    elif target_locked > 80 and target_locked <= 90:
        output_sequence.append(("Target Locked Score:", f"{target_locked}/100 [ Warning ]", "yellow"))
    else:
        output_sequence.append(("Target Locked Score:", f"{target_locked}/100 [ Critical ]", "red"))

    ok_message = ok_from_visual_colors([color for _, _, color in output_sequence[1:]])
    
    diagnostic_2_visual.format_visual((
        target_locked, ok_message, firing_readiness_score, integrity_percent
    ))

    return output_sequence