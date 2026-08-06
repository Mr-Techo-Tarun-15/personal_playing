import random
from visuals.n_s_d_image import diagnostic_5_visual
from .common_functions import ok_from_visual_colors

def navigation_systems_diagnostics() -> list[tuple[str, str, str]]:
    output_sequence: list[tuple[str, str, str]] = [
        ("Running Navigation Systems Diagnostics...", "", "white")   
    ]
    
    airspeed: int = random.randint(100, 121) # Truly by chance (100, 200)
    
    if airspeed <= 120 and airspeed >= 100:
        output_sequence.append(("Electrical Output:", f"{airspeed} KTS [ KEEP VEHICLE STEADY ]", "green"))
    elif airspeed <= 150 and airspeed >= 120:
        output_sequence.append(("Electrical Output:", f"{airspeed} KTS [ BE CAREFUL ]", "yellow"))
    else:
        output_sequence.append(("Electrical Output:", f"{airspeed} KTS [ PLEASE BE CAUTIOUS ]", "red"))
        
    ok_message = ok_from_visual_colors([color for _, _, color in output_sequence[1:]])
    
    diagnostic_5_visual.format_visual((ok_message, airspeed))
    
    return output_sequence