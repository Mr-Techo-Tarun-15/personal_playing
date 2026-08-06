from visuals.visuals_class import Visuals

visual_1 = """
|   [ NAV ADVISORY: ALT 35,000FT // CLOUD COVER: 12% // FIRING LOCK SCORE {}/100 ]  |
|                                  CANON STATUS: {}                                 |
|   ___________________________________________________________________________     |
|   -  -  -  -  -  -  -  -  -  -  [ HATCH ENGAGED ]  -  -  -  -  -  -  -  -  -      |
|          ___________________________________________________________              |
|   ______/                 SKY VEHICLE ARMORED HULL                  \______       |
|   __________________     _______________________     ______________________       |
|                     \   /   [SYS: DEPLOYED]     \   /  [NAV OUTLET: BEARING 270]  |
|                      \_/                         \_/                              |
|   ____________________|                           |____________________           |
|          - - - - - - - \                         / - - - - - - -                  |
|                       /                           \                               |
|                       |   [ HATCH COMPARTMENT ]   |       _|_ [TGT-LOC]           |
|      [ ANGLE: -45° ]  |                           |        |  (34.8, -118.2)      |
|                                                                                   |
|                       |      \             /      |       +                       |
|                        \      \___________/      /                                |
|                        \                       /                                  |
|                          \_______       _______/                                  |
|                                  |     |                                          |
|                                  |     |                                          |
|                                  |  #  | <- Heavy Rotational Turret               |
|               - - - - - - - - - -|_____|- - - - - - - - - -                       |
|                                 /     /                                           |
|                                /     /                                            |
|             \                 /     /   <- Cannon Barrel Pointing Down            |
|              \               /     /       (45° Counterclockwise Depression)      |
|       ----(  x  )----       /     /                                               |
|              /   |         /     /   [MAG-ACCEL: 98.4%]                           |
|             /    |        /     /                                                 |
|                  |       /     /                                                  |
|                         /_____/                                                   |
|                        [LAUNCH]                                                   |
|                          / /    \ \                                               |
|                         / /      \ \   <- High-Energy Antimatter Beam             |
|                        / /        \ \     Searing Downward                        |
|                       / /          \ \                                            |
|                      / /     ::     \ \      .-"-.                                |
|                     / /     ::::     \ \    | (X) | [TGT RETICLE LOCK]            |
|                    v v     ::::::     v v    '-.-'                                |
|     [BEAM CHARGE]         ::::::::                                                |
|     [|||||||||||99%]      '::::::'                                                |
|     [FIRING READINESSS]     '::'                                                  |
|     [ {} ]                                                                        |
|   _________________________________________________________________________       |
|   [ WEAPON INTEGRITY: {}% // VECTOR ORIENTATION: STABLE ]                         |
"""

diagnostic_2_visual = Visuals((visual_1,))