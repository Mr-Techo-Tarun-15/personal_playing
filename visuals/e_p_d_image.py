from visuals.visuals_class import Visuals

visual_1 = """
=================================================================================
[!!] WARNING: EMER-PROTOCOL-01 // ANTIMATTER CONTAINMENT FAILURE [!!]
=================================================================================
 STATUS: CORE BREACH IMMINENT (01m 42s TO CRITICALITY) - {}

   [ CORING BAY 04 ] ----------->>> [!!!!!! CRITICAL !!!!!!]
                                  /
                                 /  <<காந்தப்புலக் கசிவு DISCHARGE BLOCK>>
    [ REACTOR TOKAMAK ] --------'

   [ PROTOCOL CHECKLIST ]:
   [ ] ENERGIZE AUXILIARY TESLA RESTRAINTS (MANUAL LEVER BAY B) 
   [ ] FLUSH FLUID COILS WITH LIQUID HELIUM RECIRCULATOR
   [ ] INITIATE REVOLVER BREECH ISOLATION PROTOCOL
   [ ] PREPARE CORE FOR EMERGENCY HULL VENT VIA UNDERBELLY HATCH

=================================================================================
[!!] PROTOCOL 01 OVERRIDE CODE REQUIRED: [ {} {} {} - {} {} {} - {} {} {} ]
=================================================================================

=================================================================================
[!!] WARNING: EMER-PROTOCOL-02 // PROPULSION CATASTROPHIC VECTOR [!!]
=================================================================================
 STATUS: MHD THRUSTER STALL // ALTITUDE DROP DETECTED

   CURRENT ALTITUDE: 35,000 FT ===> [ 29,450 FT ] v v DESCENT v v
   LINE PRESSURE: OVERLIMIT [############ {}%]

   [ PROTOCOL CHECKLIST ]:
   [ ] DECOUPLE AM-REACTOR FEED LINE FROM PUMP MODULE B3
   [ ] BLOW EMERGENCY VECTORING NOZZLE HYDRAULICS [ENGAGE SQUIBS]
   [ ] ORIENT STEERING FLAPS TO WIND-GLIDE CONFIGURATION
   [ ] FIRE AUXILIARY RECOIL BOOSTER PACKS FOR LIFT ASSIST

=================================================================================
[!!] HOVER MODE AUTOPILOT FAIL // MANUALLY ENGAGE FLY-BY-WIRE YOKE
=================================================================================
"""

visual_2 = """
=================================================================================
[!!] WARNING: EMER-PROTOCOL-03 // HUD NAVIGATION / WINDSHIELD SHATTER [!!]
=================================================================================
 STATUS: FORWARD HULL INTEGRITY COMPROMISED // BRIDGE DECOMPRESSION

   VISION OBSTRUCTED: 95% STATIC // SENSORS ARMORED APERTURE CLOSED

        [BLIND FLIGHT MODE ENGAGED]
               .---.
              /     \    <-- INSTRUMENT ONLY FLIGHT

             |  (o)  |       ALIGN PITCH TO SYNCHRONIZED VECTOR
              \     / 
               '---'

   [ PROTOCOL CHECKLIST ]:
   [ ] SECURE PRESSURIZED BLAST SHUTTERS OVER COCKPIT WINDSHIELD
   [ ] TRANSFER FLIGHT CONSOLE READING TO MECHANICAL AUXILIARY HUD
   [ ] ENGAGE LOWER SCAN RADAR TARGET RETICLE LOCK FOR FLY-BY-STARS
   [ ] SWITCH COM CHANNELS TO EMERGENCY GROUND BEACON (FREQ_4.11)

=================================================================================
[!!] SECURE OXYGEN MASKS IMMEDIATELY // PRESSURIZING BRIDGE CHAMBER
=================================================================================

=================================================================================
[!!] WARNING: EMER-PROTOCOL-04 // WEAPON LAUNCH IGNITION FAULT [!!]
=================================================================================
 STATUS: AM-PARTICLE FLOW ACCELERATION OVERLOAD // MUZZLE LOCK COIL SEIZED
 
   [MUZZLE BLOCKED] === (x) ===> PLASMA BACK-PRESSURE ACCUMULATING
   BARREL TEMPERATURE: [|||||||||||||| {}°C] MAXIMUM EXCEEDED

   [ PROTOCOL CHECKLIST ]:
   [ ] IMMEDIATELY SHUT DOWN MAGNETOHYDRODYNAMIC ACCELERATOR POWER
   [ ] DISENGAGE INTERLOCK PRESSURE CLAMPS ON ROTARY BREECH
   [ ] DROP RECOIL RECEPTACLE SPRINGS TO FULL DAMPENING DETENT
   [ ] MANUAL DISCHARGE OVERRIDE: DETONATE BARREL SEVERANCE CHARGES

=================================================================================
[!!] DO NOT FIRE LAUNCH SEQUENCE // CORE EJECTION IS READY FOR DEPLOYMENT
=================================================================================
"""

diagnostic_8_images = Visuals((visual_1, visual_2))

