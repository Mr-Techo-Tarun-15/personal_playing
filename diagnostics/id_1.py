import random
from visuals.am_s_u_d_image import diagnostic_1_visuals
from .common_functions import ok_from_visual_colors

def antimatter_storage_units_diagnostics() -> list[tuple[str, str, str]]:
    output_sequence: list[tuple[str, str, str]] = [
        ("Running Antimatter Storage Units Diagnostics...", "", "white")
    ]
    
    integrity_percent: int = random.randint(90, 100)       # Truly by chance (78, 100)
    pressure_atms: int = random.randint(19, 22)            # Truly by chance (15, 22)
    antimatter_quantity: int = random.randint(345, 355)    # Truly by chance (340, 355)
    penning_trap_conditions: int = random.randint(8, 10)   # Truly by chance (1, 10)
    
    if integrity_percent > 90 and integrity_percent <= 100:
        output_sequence.append(("Antimatter Storage Units Integrity:", f"{integrity_percent}% [ Nominal ]", "green"))
    elif integrity_percent > 80 and integrity_percent <= 90:
        output_sequence.append(("Antimatter Storage Units Integrity:", f"{integrity_percent}% [ Warning ]", "yellow"))
    else:
        output_sequence.append(("Antimatter Storage Units Integrity:", f"{integrity_percent}% [ Critical ]", "red"))
        
    if pressure_atms >= 20 and pressure_atms <= 22:
        output_sequence.append(("Antimatter Storage Units Pressure:", f"{pressure_atms} atms [ Nominal ]", "green"))
    else:
        output_sequence.append(("Antimatter Storage Units Pressure:", f"10^-{pressure_atms} atms [ Critical ]", "red"))
        
    if antimatter_quantity >= 345 and antimatter_quantity <= 355:
        output_sequence.append(("Antimatter Storage Units Quantity:", f"{antimatter_quantity} g [ Nominal ]", "green"))
    else:
        output_sequence.append(("EMERGENCY ALERT! STORAGE UNIT HAS BEEN BREACHED!", f"{antimatter_quantity} g [ Critical ]", "red"))
    
    if penning_trap_conditions >= 8 and penning_trap_conditions <= 10:
        output_sequence.append(("Penning Trap Conditions:", f"{penning_trap_conditions}/10 [ Nominal ]", "green"))
    elif penning_trap_conditions >= 5 and penning_trap_conditions < 8:
        output_sequence.append(("Penning Trap Conditions:", f"{penning_trap_conditions}/10 [ Warning ]", "yellow"))
    else:
        output_sequence.append(("Penning Trap Conditions:", f"{penning_trap_conditions}/10 [ Critical ]", "red"))

    ok_message = ok_from_visual_colors([color for _, _, color in output_sequence[1:]])
    
    diagnostic_1_visuals.format_visual((
        ok_message, pressure_atms, 
        integrity_percent, penning_trap_conditions, 
        antimatter_quantity
    ))

    return output_sequence