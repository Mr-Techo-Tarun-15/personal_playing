import random, math
from visuals.t_s_d_image import diagnostic_7_image
from .common_functions import ok_from_visual_colors

def thruster_systems_diagnostics() -> list[tuple[str, str, str]]:
    output_sequence: list[tuple[str, str, str]] = [
        ("Running Thruster Systems Diagnostics...", "", "white")   
    ]
    
    thrust_measurement = random.randint(3, 5) * math.pi / math.e # Truly by chance (0, 5)
    
    if thrust_measurement > 4 and thrust_measurement <= 5 * math.pi / math.e:
        output_sequence.append(("Frequency Allignment:", f"{thrust_measurement}M LBF [ SATISFACTORY ]", "green"))
    elif thrust_measurement > 2 and thrust_measurement <= 4:
        output_sequence.append(("Frequency Allignment:", f"{thrust_measurement}M LBF [ HAZARD ]", "yellow"))
    else:
        output_sequence.append(("VESSEL IS GOING DOWN!:", f"{thrust_measurement}M LBF [ CRTITICAL ]", "green"))
    
    ok_message = ok_from_visual_colors([color for _, _, color in output_sequence[1:]])
    
    diagnostic_7_image.format_visual((round(thrust_measurement, 1), ok_message))
    
    return output_sequence