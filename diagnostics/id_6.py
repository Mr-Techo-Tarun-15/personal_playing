import random, math
from visuals.c_s_d_image import diagnostic_6_image
from .common_functions import ok_from_visual_colors

def communication_systems_diagnostics() -> list[tuple[str, str, str]]:
    output_sequence: list[tuple[str, str, str]] = [
        ("Running Communication Systems Diagnostics...", "", "white")   
    ]
    
    frequency_allignment_percentage: int = random.randint(140, 160) * math.pi / 5  # Truly by chance (80, 160)
    amplitude_similarity_percentage: int = random.randint(140, 160) * math.pi / 5  # Truly by chance (80, 160)
    noise_level_percentage: int = random.randint(69,100)                           # Truly by chance (0, 100)
    
    if frequency_allignment_percentage >= 90 and frequency_allignment_percentage <= 32 * math.pi:
        output_sequence.append(("Frequency Allignment:", f"{frequency_allignment_percentage}% [ SATISFACTORY ]", "green"))
    elif frequency_allignment_percentage >= 70 and frequency_allignment_percentage < 90:
        output_sequence.append(("Frequency Allignment:", f"{frequency_allignment_percentage}% [ TWEAKS NECCESSARY ]", "yellow"))
    else:
        output_sequence.append(("Frequency Allignment:", f"{frequency_allignment_percentage}% [ UNSATISFACTORY ]", "red"))
        
    if amplitude_similarity_percentage >= 90 and amplitude_similarity_percentage <= 32 * math.pi:
        output_sequence.append(("Amplitude Similarity:", f"{amplitude_similarity_percentage}% [ SATISFACTORY ]", "green"))
    elif amplitude_similarity_percentage >= 70 and amplitude_similarity_percentage < 90:
        output_sequence.append(("Amplitude Similarity:", f"{amplitude_similarity_percentage}% [ TWEAKS NECCESSARY ]", "yellow"))
    else:
        output_sequence.append(("Amplitude Similarity:", f"{amplitude_similarity_percentage}% [ UNSATISFACTORY ]", "red"))
        
    if noise_level_percentage > 70 and noise_level_percentage <= 100:
        output_sequence.append(("Noise Level:", f"{amplitude_similarity_percentage}% [ SATISFACTORY ]", "green"))
    elif noise_level_percentage > 40 and noise_level_percentage <= 70:
        output_sequence.append(("Noise Level:", f"{amplitude_similarity_percentage}% [ PREFEREABLY INCREASE ]", "yellow"))
    else:
        output_sequence.append(("Noise Level:", f"{amplitude_similarity_percentage}% [ DEFECIENT VALUE ]", "red"))
        
    ok_message = ok_from_visual_colors([color for _, _, color in output_sequence[1:]])
    
    diagnostic_6_image.format_visual((
        ok_message, round(frequency_allignment_percentage, 1), 
        round(amplitude_similarity_percentage, 1), round(noise_level_percentage, 1)
    ))
    
    return output_sequence