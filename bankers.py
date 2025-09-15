# Reads a non-negative integer from user input with validation
def read_int(prompt):
    while True:  # Infinite loop until valid input is received
        try:
            value = int(input(prompt))  # Prompt user for input and convert to integer
            if value < 0:  # Validate non-negative constraint
                raise ValueError("Value must be non-negative.")
            return value  # Return the valid input
        except ValueError as e:  # Catch other invalid inputs
            print("Invalid input:", e)
            
# Reads a matrix of size rows x cols from user input with validation
def read_matrix(rows, cols, name="matrix"):
    matrix = []  # Initialize empty matrix
    for i in range(rows):  # Loop for each required row
        while True:  # Retry until valid row is entered
            try:
                # Prompt user for row input and convert to list of integers
                row = list(map(int, input(f"Enter row {i} of {name} (space-separated {cols} integers): ").split()))
                if len(row) != cols:  # Validate correct number of columns
                    raise ValueError(f"Expected {cols} values, got {len(row)}.")
                if any(val < 0 for val in row):  # Validate non-negative values
                    raise ValueError("All values must be non-negative.")
                matrix.append(row)  # Add valid row to matrix
                break
            except ValueError as e:  # Catch conversion/validation errors
                print("Invalid input:", e)
    return matrix  # Return completed matrix
    
# Reads a vector of given length from user input with validation
def read_vector(length, name="vector"):
    while True:  # Retry until valid input
        try:
            # Prompt for input and convert to integer list
            vec = list(map(int, input(f"Enter {name} (space-separated {length} integers): ").split()))
            if len(vec) != length:  # Validate correct length
                raise ValueError(f"Expected {length} values, got {len(vec)}.")
            if any(val < 0 for val in vec):  # Validate non-negative values
                raise ValueError("All values must be non-negative.")
            return vec  # Return valid vector
        except ValueError as e:  # Catch conversion/validation errors
            print("Invalid input:", e)

# Displays a matrix with a label, prepending each row with its process name
def display_matrix(matrix, label):
    print(f"\n{label}:")  # Print matrix label
    for i, row in enumerate(matrix):  # Loop through rows with index
        print(f"P{i}", end="\t")  # Print process identifier (P0, P1, etc.)
        print("\t".join(map(str, row)))  # Convert row to strings and join with tabs

# Calculates the 'need' matrix
def calculate_need(maximum, allocation):
    # For each process i and resource j, calculate need[i][j]
    return [[maximum[i][j] - allocation[i][j] for j in range(len(maximum[0]))] for i in range(len(maximum))]

# Computes the currently available resources
def compute_initial_available(total_resources, allocation):
    allocated = [0] * len(total_resources)  # Initialize sum of allocated resources
    for row in allocation:  # For each process's allocation
        for i in range(len(total_resources)):  # For each resource type
            allocated[i] += row[i]  # Sum allocations for this resource
    # Calculate available
    return [total_resources[i] - allocated[i] for i in range(len(total_resources))]

# Core of Banker's Algorithm:
# Checks if it's possible to run all processes safely without running out of resources
def banker(processes, resources, max_matrix, allocation_matrix, total_resources):
    need = calculate_need(max_matrix, allocation_matrix)  # How much more each process still needs
    available = compute_initial_available(total_resources, allocation_matrix)  # Calculate resources currently available
    finish = [False] * processes  # Keep track of whether each process has finished
    safe_seq = []

    print("\nSTEP BY STEP PROCESS:")
    step = 0  # Initialize
    while len(safe_seq) < processes:  # Keep running until all processes are finished
        print(f"\nStep {step}: Available = {tuple(available)}")  # Show current available resources
        print("Checking each process:")  # Start checking which process can safely run
        for i in range(processes):  # Go through each process
            if not finish[i]:  # If this process hasn't finished yet
                # Check if need <= available
                cond = all(need[i][j] <= available[j] for j in range(resources))
                print(f"P{i}: Need {need[i]} <= Available {tuple(available)}? {'Yes' if cond else 'No'}")

        executed = False  # Track whether any process was able to run this round

        for i in range(processes):  # Try to run each process again
            if not finish[i] and all(need[i][j] <= available[j] for j in range(resources)):  # If it's safe to run
                print(f"→ Executing P{i}, releasing {allocation_matrix[i]}")  # Show process is being run and its resources will be released
                for j in range(resources):  # For each resource type
                    available[j] += allocation_matrix[i][j]  # Add the released resources to available
                finish[i] = True  # Mark this process as finished
                safe_seq.append(i)  # Add this process to the safe sequence
                executed = True  # Mark that something ran this round
                print(f"   New Available = {tuple(available)}")  # Show updated available resources

        if not executed:  # If no process could be safely run this round
            break  # Exit the loop because system might be in deadlock

        step += 1  # Move to the next step

    if all(finish):  # If all processes finished successfully
        print("\n✅ The system is in a safe state.")  # System is safe
        print("Safe sequence is:", " → ".join(f"P{p}" for p in safe_seq))  # Show the safe execution order
    else:
        print("\n❌ The system is in a deadlock. No safe sequence found.") 

        
# Main function to execute the simulation
def main():
    print("=== Banker's Algorithm Simulation ===")
    # Get number of processes and resources
    processes = read_int("Number of Processes: ")
    resources = read_int("Number of Resources: ")

    print("\n--- Input Allocation Matrix ---")
    allocation = read_matrix(processes, resources, "allocation")

    print("\n--- Input Max Requirement Matrix ---")
    max_matrix = read_matrix(processes, resources, "maximum")

    print("\n--- Input Total System Resources ---")
    total_resources = read_vector(resources, "total resources")

    need = calculate_need(max_matrix, allocation)  # Calculate need matrix

    # Display all input data
    print("\n----- Entered Data -----")
    display_matrix(allocation, "Initial Allocation")
    display_matrix(max_matrix, "Maximum Requirement")
    display_matrix(need, "Need Matrix")
    print("Total System Resources:", total_resources)

    # Banker's algorithm
    banker(processes, resources, max_matrix, allocation, total_resources)
    
if __name__ == "__main__":
    main() 