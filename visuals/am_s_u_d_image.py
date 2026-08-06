from visuals.visuals_class import Visuals

visual_1 = """
    +-------------------------------------------------------------+
    |                        MAIN STATS                           |
    | ANTIMATTER CONTAINMENT CHAMBER #01                STATUS: {}|
    | FIELD STRENGTH: 99.8%  |  TEMP: 0.5 K  | PRESSURE: 10E-{}.  |
    +-------------------------------------------------------------+
    | INTEGRITY: {}%                    |          PLEASE         |
    | TRAP CONDITIONS SCORE: {}/10      |      VIEW OVERVIEW       |
    | QUANTITY: {} g                    |          ABOVE         |
    +-------------------------------------------------------------+
    |                                                             |
    |                                                             |
    |                   .       *       .                         |
    |              *         .-''''-.          .                  |
    |          .          .-'  +   '-.     *                      |
    |                    /   +   +    |          .                |
    |      *      .     |  +   [P]  +  |     *                    |
    |                    |    +   +   /         *                 |
    |          .          '-.  +   .-'     .                      |
    |             *          '-....-'          .                  |
    |       .           .             *             *             |
    |                                                             |
    +-------------------------------------------------------------+
    | PARTICLE STATS                                              |
    | - Positrons Confined:  PROPER ACCORDING TO RATIO            |
    | - Antiprotons (p-bar): PROPER ACCORDING TO RATIO            |
    | - Magnetic Trap:       Active (Quadrupole)                  |
    | - Annihilation Rate:   0.02 events/sec                      |
    +-------------------------------------------------------------+
    """

visual_2 = """
    +-------------------------------------------------------------+
    |                        MAIN STATS                           |
    | ANTIMATTER CONTAINMENT CHAMBER #01                STATUS: {}|
    | FIELD STRENGTH: 99.8%  |  TEMP: 0.5 K  | PRESSURE: 10E-{}.  |
    +-------------------------------------------------------------+
    | INTEGRITY: {}%                    |          PLEASE         |
    | TRAP CONDITIONS SCORE: {}/10      |      VIEW OVERVIEW       |
    | QUANTITY: {} g                    |          ABOVE         |
    +-------------------------------------------------------------+
    |                                                             |
    |                                                             |
    |                   .       *       .                         |
    |              *         .-''''-.          .                  |
    |          .          .-'  +   '-.     *                      |
    |                    /   +   +    |          .                |
    |      *      .     |  +   [P]  +  |     *                    |
    |                    |    +   +   |         *                 |
    |          .          '-.  +   .-'     .                      |
    |             *          '-....-'          .                  |
    |       .           .             *             *             |
    |                                                             |
    +-------------------------------------------------------------+
    | PARTICLE STATS                                              |
    | - Positrons Confined:  PROPER ACCORDING TO RATIO            |
    | - Antiprotons (p-bar): PROPER ACCORDING TO RATIO            |
    | - Magnetic Trap:       Active (Quadrupole)                  |
    | - Annihilation Rate:   0.02 events/sec                      |
    +-------------------------------------------------------------+
    """
    
diagnostic_1_visuals = Visuals((visual_1, visual_2))