from gui_code import menu
from termcolor import colored
from typing import Callable

from diagnostics.id_1 import antimatter_storage_units_diagnostics
from diagnostics.id_2 import weapon_systems_integrity_diagnostics
from diagnostics.id_3 import launch_mechanism_diagnostics
from diagnostics.id_4 import power_systems_diagnostics
from diagnostics.id_5 import navigation_systems_diagnostics
from diagnostics.id_6 import communication_systems_diagnostics
from diagnostics.id_7 import thruster_systems_diagnostics
from diagnostics.id_8 import emergency_protocols_diagnostics
import visuals


DIAGNOSTIC_INDEX: dict[int, tuple[str, Callable[[], list[tuple[str, ...]]]]] = {
    0: ("Antimatter Storage Units Diagnostics", antimatter_storage_units_diagnostics),
    1: ("Weapon Systems Integrity Diagnostics", weapon_systems_integrity_diagnostics),
    2: ("Launch Mechanism Diagnostics", launch_mechanism_diagnostics),
    3: ("Power Systems Diagnostics", power_systems_diagnostics),
    4: ("Navigation Systems Diagnostics", navigation_systems_diagnostics),
    5: ("Communication Systems Diagnostics", communication_systems_diagnostics),
    6: ("Thruster Systems Diagnostics", thruster_systems_diagnostics),
    7: ("Emergency Protocols Diagnostics", emergency_protocols_diagnostics),
}

VISUAL_INDEX: dict[str, object] = {
    "Antimatter Storage Units Diagnostics": visuals.am_s_u_d_image.diagnostic_1_visuals,
    "Weapon Systems Integrity Diagnostics": visuals.w_s_i_d_image.diagnostic_2_visual,
    "Launch Mechanism Diagnostics": visuals.l_m_d_image.diagnostic_3_visual,
    "Power Systems Diagnostics": visuals.p_s_d_image.diagnostic_4_visual,
    "Navigation Systems Diagnostics": visuals.n_s_d_image.diagnostic_5_visual,
    "Communication Systems Diagnostics": visuals.c_s_d_image.diagnostic_6_image,
    "Thruster Systems Diagnostics": visuals.t_s_d_image.diagnostic_7_image,
    "Emergency Protocols Diagnostics": visuals.e_p_d_image.diagnostic_8_images
}

def show_diagnostics():
    TITLE: str = "Diagnostics Menu"
    OPTIONS: list[str] = [
        "Antimatter Storage Units Diagnostics", # ID: 1
        "Weapon Systems Integrity Diagnostics", # ID: 2
        "Launch Mechanism Diagnostics",         # ID: 3
        "Power Systems Diagnostics",            # ID: 4
        "Navigation Systems Diagnostics",       # ID: 5
        "Communication Systems Diagnostics",    # ID: 6
        "Thruster Systems Diagnostics",         # ID: 7
        "Emergency Protocols Diagnostics"       # ID: 8
    ]
    selected_option = menu(TITLE, OPTIONS, color='cyan')
    return DIAGNOSTIC_INDEX[selected_option]