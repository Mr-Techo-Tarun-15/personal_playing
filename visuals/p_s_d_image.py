from visuals.visuals_class import Visuals

visual_1 = """
======================= DIAGRAM: AM-CATALYZED TOKAMAK CORE =======================
                        _______________________________
                                    STATUS
                                      {}
                        |  [MAIN POWER STATION GENERATOR]|
    ____________________|_______________________________|____________________
    |                                                                         |
    |                                                                         |
    |   [PRIMARY FUEL INTAKE]               [CONTAINMENT REINFORCEMENT FIELD] |
    |     (DEUTERIUM / TRITIUM)                        (750 TESLA)            |
    |            |                                          |                 |
    |            v         . - ~ ~ ~ ~ ~ ~ ~ - .            v                 |
    |         _______  . '                       ' .  _______                 |
    |        [VALVE-A]/      =================       \[VALVE-B]               |
    |        [=======|      /  _ _ _ _ _ _ _  \       |=======]               |
    |                |     |  /  ___________  \  |    |                       |
    |   (AM-BEAM)    |     | |  /   (X)   \  | |    |   [ENERGY HARVESTER]    |
    |   ===(:::)====>|====>| | | CORE SINK | | | |===>|===[GRID BUS LINES]    |
    |   (INJECTION)  |     | |  \____{}______/  | |    |   [OUTPUT: {} kWh]   |
    |                |     |  \ _ _ _ _ _ _ _ /  |    |                       |
    |        [=======|      \                 /       |=======]               |
    |        [_______]\        PLASMA TORUS  /        /[_______]              |
    |                  . '                       ' .                          |
    |                      ' - _ _ _ _ _ _ _ _ - '                            |
    |                                                                         |
    +-------------------------------------------------------------------------+
    |                 [    BATTERY STABILITY SCORE     ]                      |
    |                               {}                                        |
    |                               |                                         |
    |                               v                                         |
    |                 [ POWER DISTRIBUTION CHANNELS ]                         |
    |                               |                                         |
    |        +----------------------+----------------------+                  |
    |        |                                             |                  |
    |        v                                             v                  |
    |  [SHIELDING RECIRC]                            [CAN_BUS_LINE]           |
    |  EM-EMISSION: 0.02%                            WEAPON CONDENSERS: 100%  |
    |  THERMAL EXHAUST RECOV                         VOLTAGE: STABLE          |
    |                                                                         |
    ===========================================================================
"""

diagnostic_4_visual = Visuals((visual_1,))
