import random, math
from visuals.e_p_d_image import diagnostic_8_images
from .common_functions import ok_from_visual_colors

def emergency_protocols_diagnostics() -> list[tuple[str, str, str]]:
    output_sequence: list[tuple[str, str, str]] = [
        ("Running Thruster Systems Diagnostics...", "", "white")   
    ]
    
    code_1, code_2, code_3 = random.randint(0,9), random.randint(0,9), random.randint(0,9)
    code_4, code_5, code_6 = random.randint(0,9), random.randint(0,9), random.randint(0,9)
    code_7, code_8, code_9 = random.randint(0,9), random.randint(0,9), random.randint(0,9)
    output_sequence.append(
        (
            "Generated Code:", 
            f"{code_1} {code_2} {code_3} - {code_4} {code_5} {code_6} - {code_7} {code_8} {code_9} [ SATISFACTORY ]",
            "green"
        ),
    )
    
    line_pressure_overlimit_percentage: int = random.randint(100, 112) # Truly by chance (100, 150)
    extra_temperature: int = random.randint(100, 112)                  # Truly by chance (100, 150)
    
    if line_pressure_overlimit_percentage > 100 and line_pressure_overlimit_percentage <= 110:
        output_sequence.append(("Line Pressure Overlimit!", f"{line_pressure_overlimit_percentage}% [ MINIMAL DANGER ]", "red"))
    elif line_pressure_overlimit_percentage > 120 and line_pressure_overlimit_percentage <= 140:
        output_sequence.append(("Line Pressure Overlimit!", f"{line_pressure_overlimit_percentage}% [ IMMEDIATE DANGER ]", "red"))
    else:
        output_sequence.append(("Line Pressure Overlimit!", f"{line_pressure_overlimit_percentage}% [ EXTREME DANGER ]", "red"))
        
    if extra_temperature > 100 and extra_temperature <= 110:
        output_sequence.append(("Extra Temperature", f"{line_pressure_overlimit_percentage}°C [ MINIMAL DANGER ]", "red"))
    elif extra_temperature > 110 and extra_temperature <= 120:
        output_sequence.append(("Extra Temperature", f"{line_pressure_overlimit_percentage}°C [ IMMEDIATE DANGER ]", "red"))
    else:
        output_sequence.append(("Extra Temperature", f"{line_pressure_overlimit_percentage}°C [ EXTREME DANGER ]", "red"))
        
    ok_message = ok_from_visual_colors([color for _, _, color in output_sequence[1:]])
    
    diagnostic_8_images.format_visual((
        ok_message, code_1, code_2, 
        code_3, code_4, code_5, code_6, 
        code_7, code_8, code_9, 
        line_pressure_overlimit_percentage, extra_temperature,
    ))
    
    return output_sequence