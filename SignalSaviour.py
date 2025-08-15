import time

# Simulated directions
directions = ["North", "South", "East", "West"]
signal_states = {dir: "RED" for dir in directions}

# Ambulance detected in a direction
def ambulance_detected(direction):
    print(f"\n🚨 Ambulance detected at {direction} signal!")
   
    # Set all signals to RED
    for dir in directions:
        signal_states[dir] = "RED"
   
    # Set ambulance direction to GREEN
    signal_states[direction] = "GREEN"
   
    # Print signal status
    print_signal_states()
   
    # Wait for ambulance to pass
    time.sleep(5)  # simulate 5 seconds for ambulance to pass
   
    print(f"✅ Ambulance has passed {direction}...\nResuming normal operation.\n")
    resume_normal_cycle()

# Print current signal states
def print_signal_states():
    print("Current Signal Status:")
    for dir in directions:
        print(f" - {dir}: {signal_states[dir]}")

# Resume normal signal cycle
def resume_normal_cycle():
    for dir in directions:
        signal_states[dir] = "GREEN"
        print_signal_states()
        time.sleep(3)  # simulate signal duration
        signal_states[dir] = "RED"

# Example Simulation
if __name__ == "__main__":
    print("🚦 Starting normal traffic signal simulation...\n")
    resume_normal_cycle()  # Initial normal cycle
   
    # Simulate ambulance detection
    ambulance_detected("East")
