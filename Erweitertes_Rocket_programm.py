import time
import random

def check_list():
    while True:
        print("Choose your problem: \n")
        print(
            "1. Fuel Pressure low/high \n"
            "2. Engine Temperature low/high \n"
            "3. Fuel Level low/high \n"
            "4. Oxidizer Level low/high \n"
            "5. Engine Ignition Failure \n"
            "6. Thrust Oscillation / Pogo Effect \n"
            "7. Engine Shutdown / Failure \n"
            "8. Pressure Sensor Fault \n"
            "9. Temperature Sensor Fault \n"
            "10. Telemetry / Communication Loss \n"
            "11. Gimbal / Thrust Vector Control Failure \n"
            "12. Navigation System Error / Drift \n"
            "13. Autopilot Software Malfunction \n"
            "14. Wind / Turbulence High \n"
            "15. Lightning / Static Discharge \n"
            "16. Structural Stress / Overload \n"
            "17. Vibrations / Resonance Damage \n"
            "18. Fairing / Payload Cover Separation Failure \n"
            "19. Fuel Leak \n"
            "20. Fuel Supply Blockage \n"
            "Type 'exit' to quit the program \n"
        )
        problem_id = input("Enter the number of your problem_id: ")
        # Simulate handling each issue with potential solutions
        if problem_id == '1':
            correct_solution = random.choice(["1", "2", "3"])
            while True:    
                print("fuel_pressure_issue")
                print(
                    "Available solutions: \n"
                    "1. Check fuel lines for blockages or leaks \n"
                    "2. Inspect fuel pumps and replace if faulty \n"
                    "3. Verify fuel tank pressure and refill if necessary \n"
                )
                user_solution = input("Enter the number of your problem_id: ")
                if user_solution == '1':
                    print("Checking fuel lines...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Blockage found and cleared.")
                        break
                    else:
                        print("No blockages found.")
                elif user_solution == '2':
                    print("Inspecting fuel pumps...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty pump found and replaced.")
                        break
                    else:
                        print("All pumps functioning normally.")
                elif user_solution == '3':
                    print("Verifying fuel tank pressure...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Fuel tank refilled to optimal pressure.")
                        break
                    else:
                        print("Fuel tank pressure is within acceptable range.")
        elif problem_id == '2':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("engine_temperature_issue")
                print(
                    "solutions: \n"
                    "1. Check cooling systems and fluid levels \n"
                    "2. Inspect engine components for overheating signs \n"
                    "3. Verify temperature sensors and replace if faulty \n"
                )
                user_solution = input("Enter the number of your problem_id: ")
                if user_solution == '1':
                    print("Checking cooling systems...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Cooling system issue found and resolved.")
                        break
                    else:
                        print("Cooling systems functioning normally.")
                elif user_solution == '2':
                    print("Inspecting engine components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Overheating signs found and addressed.")
                        break
                    else:
                        print("No overheating signs detected.")
                elif user_solution == '3':
                    print("Verifying temperature sensors...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty sensor found and replaced.")
                        break
                    else:
                        print("All sensors functioning normally.")
        elif problem_id == '3':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("fuel_level_issue")
                print(
                    "solutions: \n"
                    "1. Check fuel tank for leaks or damage \n"
                    "2. Inspect fuel lines and connections \n"
                    "3. Verify fuel level sensors and replace if faulty \n"
                )
                user_solution = input("Enter the number of your problem_id")
                if user_solution == '1':
                    print("Checking fuel tank...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Leak or damage found and repaired.")
                        break
                    else:
                        print("Fuel tank is intact.")
                elif user_solution == '2':
                    print("Inspecting fuel lines and connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and resolved.")
                        break
                    else:
                        print("All lines and connections are secure.")
                elif user_solution == '3':
                    print("Verifying fuel level sensors...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty sensor found and replaced.")
                        break
                    else:
                        print("All sensors functioning normally.")
        elif problem_id == '4':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("oxidizer_level_issue")
                print(
                    "solutions: \n"
                    "1. Check oxidizer tank for leaks or damage \n"
                    "2. Inspect oxidizer lines and connections \n"
                    "3. Verify oxidizer level sensors and replace if faulty \n"
                )
                user_solution = input("Enter the number of your problem_id")
                if user_solution == '1':
                    print("Checking oxidizer tank...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Leak or damage found and repaired.")
                        break
                    else:
                        print("Oxidizer tank is intact.")
                elif user_solution == '2':   
                    print("Inspecting oxidizer lines and connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and resolved.")
                        break
                    else:
                        print("All lines and connections are secure.")
                elif user_solution == '3':
                    print("Verifying oxidizer level sensors...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty sensor found and replaced.")
                        break
                    else:
                        print("All sensors functioning normally.")
        elif problem_id == '5':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("engine_ignition_failure")
                print(
                    "solutions: \n"
                    "1. Check ignition system components \n"
                    "2. Inspect fuel and oxidizer flow to the engine \n"
                    "3. Verify electrical connections and replace if faulty \n"
                )
                user_solution = input("Enter the number of your choice")
                if user_solution == '1':
                    print("Checking ignition system components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Ignition system issue found and resolved.")
                        break
                    else:
                        print("Ignition system functioning normally.")
                elif user_solution == '2':
                    print("Inspecting fuel and oxidizer flow...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Flow issue found and addressed.")
                        break
                    else:
                        print("Fuel and oxidizer flow is normal.")
                elif user_solution == '3':
                    print("Verifying electrical connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty connection found and repaired.")
                        break
                    else:
                        print("All electrical connections are secure.")
        elif problem_id == '6':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("thrust_oscillation_pogo_effect")
                print(
                    "solutions: \n"
                    "1. Check engine mounts and structural integrity \n"
                    "2. Inspect fuel and oxidizer flow stability \n"
                    "3. Verify damping systems and replace if faulty \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking engine mounts and structural integrity...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and resolved.")
                        break
                    else:
                        print("Engine mounts and structure are sound.")
                elif user_solution == '2':
                    print("Inspecting fuel and oxidizer flow stability...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Flow instability found and addressed.")
                        break
                    else:
                        print("Fuel and oxidizer flow is stable.")
                elif user_solution == '3':
                    print("Verifying damping systems...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty damping system found and replaced.")
                        break
                    else:
                        print("All damping systems functioning normally.")
        elif problem_id == '7':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("engine_shutdown_failure")
                print(
                    "solutions: \n"
                    "1. Check engine control systems \n"
                    "2. Inspect fuel and oxidizer supply to the engine \n"
                    "3. Verify emergency shutdown procedures and systems \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking engine control systems...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Control system issue found and resolved.")
                        break
                    else:
                        print("Engine control systems functioning normally.")
                elif user_solution == '2':
                    print("Inspecting fuel and oxidizer supply...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Supply issue found and addressed.")
                        break
                    else:
                        print("Fuel and oxidizer supply is normal.")
                elif user_solution == '3':
                    print("Verifying emergency shutdown procedures...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and resolved.")
                        break
                    else:
                        print("Emergency shutdown systems are functional.")
        elif problem_id == '8':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("pressure_sensor_fault")
                print(
                    "solutions: \n"
                    "1. Check pressure sensors for damage or faults \n"
                    "2. Inspect wiring and connections to sensors \n"
                    "3. Replace faulty sensors \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking pressure sensors...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty sensor found and replaced.")
                        break
                    else:
                        print("All pressure sensors functioning normally.")
                elif user_solution == '2':
                    print("Inspecting wiring and connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and repaired.")
                        break
                    else:
                        print("All wiring and connections are secure.")
                elif user_solution == '3':
                    print("Replacing faulty sensors...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty sensor replaced successfully.")
                        break
                    else:
                        print("No faulty sensors to replace.")
        elif problem_id == '9':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("temperature_sensor_fault")
                print(
                    "solutions: \n"
                    "1. Check temperature sensors for damage or faults \n"
                    "2. Inspect wiring and connections to sensors \n"
                    "3. Replace faulty sensors \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking temperature sensors...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty sensor found and replaced.")
                        break
                    else:
                        print("All temperature sensors functioning normally.")
                elif user_solution == '2':
                    print("Inspecting wiring and connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and repaired.")
                        break
                    else:
                        print("All wiring and connections are secure.")
                elif user_solution == '3':
                    print("Replacing faulty sensors...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty sensor replaced successfully.")
                        break
                    else:
                        print("No faulty sensors to replace.")
        elif problem_id == '10':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("telemetry_communication_loss")
                print(
                    "solutions: \n"
                    "1. Check communication systems and antennas \n"
                    "2. Inspect wiring and connections to communication equipment \n"
                    "3. Reset communication systems \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking communication systems...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and resolved.")
                        break
                    else:
                        print("Communication systems functioning normally.")
                elif user_solution == '2':
                    print("Inspecting wiring and connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and repaired.")
                        break
                    else:
                        print("All wiring and connections are secure.")
                elif user_solution == '3':
                    print("Resetting communication systems...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Communication systems reset successfully.")
                        break
                    else:
                        print("No issues found during reset.")
        elif problem_id == '11':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("gimbal_thrust_vector_control_failure")
                print(
                    "solutions: \n"
                    "1. Check gimbal motors and actuators \n"
                    "2. Inspect wiring and connections to gimbal systems \n"
                    "3. Replace faulty gimbal components \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking gimbal motors and actuators...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty component found and replaced.")
                        break
                    else:
                        print("All gimbal components functioning normally.")
                elif user_solution == '2':
                    print("Inspecting wiring and connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and repaired.")
                        break
                    else:
                        print("All wiring and connections are secure.")
                elif user_solution == '3':
                    print("Replacing faulty gimbal components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty component replaced successfully.")
                        break
                    else:
                        print("No faulty components to replace.")
        elif problem_id == '12':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("navigation_system_error_drift")
                print(
                    "solutions: \n"
                    "1. Check navigation system components \n"
                    "2. Inspect sensors and input data for accuracy \n"
                    "3. Update navigation software and algorithms \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking navigation system components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and resolved.")
                        break
                    else:
                        print("Navigation system functioning normally.")
                elif user_solution == '2':
                    print("Inspecting sensors and input data...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Inaccurate data found and corrected.")
                        break
                    else:
                        print("All sensors and data are accurate.")
                elif user_solution == '3':
                    print("Updating navigation software and algorithms...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Software updated successfully.")
                        break
                    else:
                        print("No updates needed.")
        elif problem_id == '13':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("autopilot_software_malfunction")
                print(
                    "solutions: \n"
                    "1. Check autopilot software for bugs or errors \n"
                    "2. Inspect hardware components supporting autopilot \n"
                    "3. Reinstall or update autopilot software \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking autopilot software...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Bug found and fixed.")
                        break
                    else:
                        print("Autopilot software functioning normally.")
                elif user_solution == '2':
                    print("Inspecting hardware components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty hardware found and replaced.")
                        break
                    else:
                        print("All hardware components are functioning normally.")
                elif user_solution == '3':
                    print("Reinstalling or updating autopilot software...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Software reinstalled/updated successfully.")
                        break
                    else:
                        print("No issues found during reinstall/update.")
        elif problem_id == '14':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("wind_turbulence_high")
                print(
                    "solutions: \n"
                    "1. Monitor weather conditions and adjust launch parameters \n"
                    "2. Inspect structural integrity of the vehicle \n"
                    "3. Delay launch if conditions are unsafe \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Monitoring weather conditions...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Launch parameters adjusted successfully.")
                        break
                    else:
                        print("Weather conditions are stable.")
                elif user_solution == '2':
                    print("Inspecting structural integrity...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Structural issue found and resolved.")
                        break
                    else:
                        print("Vehicle structure is sound.")
                elif user_solution == '3':
                    print("Delaying launch...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Launch delayed successfully.")
                        break
                    else:
                        print("Conditions are safe for launch.")
        elif problem_id == '15':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("lightning_static_discharge")
                print(
                    "solutions: \n"
                    "1. Inspect lightning protection systems \n"
                    "2. Check for damage to electrical systems \n"
                    "3. Ground the vehicle properly \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Inspecting lightning protection systems...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Protection system issue found and resolved.")
                        break
                    else:
                        print("Lightning protection systems functioning normally.")
                elif user_solution == '2':
                    print("Checking for damage to electrical systems...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Damage found and repaired.")
                        break
                    else:
                        print("No damage detected in electrical systems.")
                elif user_solution == '3':
                    print("Grounding the vehicle...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Vehicle grounded successfully.")
                        break
                    else:
                        print("Vehicle is already properly grounded.")
        elif problem_id == '16':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("structural_stress_overload")
                print(
                    "solutions: \n"
                    "1. Inspect structural components for damage or wear \n"
                    "2. Check load distribution and balance \n"
                    "3. Reinforce or repair structural components as needed \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Inspecting structural components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Damage found and repaired.")
                        break
                    else:
                        print("All structural components are intact.")
                elif user_solution == '2':
                    print("Checking load distribution and balance...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Load distribution adjusted successfully.")
                        break
                    else:
                        print("Load distribution is optimal.")
                elif user_solution == '3':
                    print("Reinforcing or repairing structural components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Structural components reinforced/repaired successfully.")
                        break
                    else:
                        print("No repairs needed.")
        elif problem_id == '17':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("vibrations_resonance_damage")
                print(
                    "solutions: \n"
                    "1. Inspect for signs of vibration damage \n"
                    "2. Check damping systems and replace if faulty \n"
                    "3. Adjust launch parameters to minimize vibrations \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Inspecting for signs of vibration damage...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Vibration damage found and repaired.")
                        break
                    else:
                        print("No vibration damage detected.")
                elif user_solution == '2':
                    print("Checking damping systems...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty damping system found and replaced.")
                        break
                    else:
                        print("All damping systems functioning normally.")
                elif user_solution == '3':
                    print("Adjusting launch parameters...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Launch parameters adjusted successfully.")
                        break
                    else:
                        print("Current launch parameters are optimal.")
        elif problem_id == '18':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("fairing_payload_cover_separation_failure")
                print(
                    "solutions: \n"
                    "1. Check separation mechanisms and actuators \n"
                    "2. Inspect wiring and connections to separation systems \n"
                    "3. Replace faulty separation components \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Checking separation mechanisms and actuators...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty component found and replaced.")
                        break
                    else:
                        print("All separation components functioning normally.")
                elif user_solution == '2':
                    print("Inspecting wiring and connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Issue found and repaired.")
                        break
                    else:
                        print("All wiring and connections are secure.")
                elif user_solution == '3':
                    print("Replacing faulty separation components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty component replaced successfully.")
                        break
                    else:
                        print("No faulty components to replace.")
        elif problem_id == '19':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("fuel_leak")
                print(
                    "solutions: \n"
                    "1. Inspect fuel lines and tanks for leaks \n"
                    "2. Check seals and connections \n"
                    "3. Repair or replace damaged components \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Inspecting fuel lines and tanks...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Leak found and repaired.")
                        break
                    else:
                        print("No leaks detected.")
                elif user_solution == '2':
                    print("Checking seals and connections...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty seal or connection found and repaired.")
                        break
                    else:
                        print("All seals and connections are secure.")
                elif user_solution == '3':
                    print("Repairing or replacing damaged components...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Damaged components repaired/replaced successfully.")
                        break
                    else:
                        print("No repairs needed.")
        elif problem_id == '20':
            correct_solution = random.choice(["1", "2", "3"])
            while True:
                print("fuel_supply_blockage")
                print(
                    "solutions: \n"
                    "1. Inspect fuel lines for blockages \n"
                    "2. Check fuel filters and replace if clogged \n"
                    "3. Verify fuel pump operation \n"
                )
                user_solution = input()
                if user_solution == '1':
                    print("Inspecting fuel lines...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Blockage found and cleared.")
                        break
                    else:
                        print("No blockages detected.")
                elif user_solution == '2':
                    print("Checking fuel filters...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Clogged filter found and replaced.")
                        break
                    else:
                        print("All fuel filters are clean.")
                elif user_solution == '3':
                    print("Verifying fuel pump operation...")
                    time.sleep(1)
                    if user_solution == correct_solution:
                        print("Faulty pump found and replaced.")
                        break
                    else:
                        print("Fuel pump functioning normally.")
        elif problem_id == 'exit':
            print("Exiting check list.")
            break
        else:
            print("Invalid problem_id. Please select a valid problem number.")

print(
    "\n----ROCKET SIMULATION----\n"
)

print("To start the Rocket lounch simulation type 'start'")
start_problem_id = input()
if start_problem_id == "start":
    print("Initializing System Check: \n")
    time.sleep(2)
else:
    print("Invalid comment")

print("Initializing Fuel Pressure check:")
time.sleep(2)
FuelPressure = random.randint(0, 200)
if 100 <= FuelPressure <= 150:
    print(f"Fuel pressure is {FuelPressure}. Optimal")
elif 50 <= FuelPressure <= 99:
    print(f"Fuel Pressure is {FuelPressure}. Too low.")
    print("If check list is needed type 'check list' ")
    open_check_list = input()
    if open_check_list == "check list":
        print("\nOpening check list")
        check_list()
        time.sleep(2)
        print("Fuel pressure is now optimal.")
    else:
        print("Invalid command. Please open the check list.")
elif 151 <= FuelPressure <= 200:
    print(f"Fuel Pressure is {FuelPressure}. Too high.")
    print("If check list is needed type 'check list' ")
    open_check_list = input()
    if open_check_list == "check list":
        print("\nOpening check list")
        check_list()
        time.sleep(2)
    else:
        print("Invalid command. Please open the check list.")

time.sleep(2)