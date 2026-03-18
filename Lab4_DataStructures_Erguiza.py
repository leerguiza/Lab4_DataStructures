LAST_NAME = "Erguiza"  # <--- REPLACE WITH YOUR SURNAME
STUDENT_ID = "TUPM-25-0271"  # <--- REPLACE WITH YOUR ACTUAL ID

# Derive computational parameters
seed_digit = int(STUDENT_ID[-1])
id_checksum = sum(int(d) for d in STUDENT_ID if d.isdigit())
vector_dim = len(LAST_NAME)

# Encapsulate state into a Dictionary
sys_config = {
    "operator": LAST_NAME,
    "auth_id": STUDENT_ID,
    "base_seed": seed_digit,
    "checksum": id_checksum,
    "vector_dim": vector_dim,
    "status": "INITIALIZED"
}

print("=== SYSTEM CONFIGURATION ===")
for key, value in sys_config.items():
    print(f"{key.upper()}: {value}")

# Task 8: Key-Value Mappings (Dictionaries)
data_payload = {
    "identifier": sys_config["auth_id"],
    "dimension": sys_config["vector_dim"],
    "status": "active"
}

print("\n--- Payload Data ---")
for key, value in data_payload.items():
    print(f"{key.capitalize()}: {value}")

# Add new key-value pair
data_payload["efficiency_rating"] = 98.5
print(f"\nUpdated Payload: {data_payload}")

# Section B: Lists & Tuples (Tasks 5, 6, & 7)
# Task 5: Dynamic List Operations
base_val = sys_config["base_seed"]
number_sequence = [base_val, base_val + 15, sys_config["checksum"]]
print(f"\nInitial Sequence: {number_sequence}")

number_sequence.append(base_val + 20)
print(f"After Append: {number_sequence}")

# Task 6: Sequential Operations
new_numbers = [base_val + 5, sys_config["vector_dim"], base_val]
number_sequence.extend(new_numbers)
print(f"After Extend: {number_sequence}")

base_count = number_sequence.count(base_val)
print(f"Occurrences of {base_val}: {base_count}")

number_sequence.sort()
print(f"Sorted Sequence: {number_sequence}")

# Task 7: Immutable Sequences (Tuples)
fixed_coordinates = (sys_config["vector_dim"], sys_config["base_seed"], 0)
print(f"\nFixed Coordinates: {fixed_coordinates}")

x_val, y_val, z_val = fixed_coordinates
print(f"Unpacked Values -> X: {x_val}, Y: {y_val}, Z: {z_val}")

# Attempt to modify (Expected to fail)
print("\nAttempting modification...")
try:
    fixed_coordinates[0] = 99
except TypeError as error_msg:
    print(f"Modification Error: {error_msg}")

# Section C: Sets & Advanced Collections (Tasks 9 - 14)
import array
from collections import deque, defaultdict

# Task 9 & 10: Sets & Uniqueness
raw_data = [base_val, base_val + 5, base_val, sys_config["vector_dim"], base_val + 5]
print(f"\nRaw List (with duplicates): {raw_data}")

unique_data = set(raw_data)
print(f"Unique Set: {unique_data}")

reference_set = {base_val, base_val + 10, base_val + 20}
print(f"Reference Set: {reference_set}")

common_elements = unique_data.intersection(reference_set)
combined_elements = unique_data.union(reference_set)
print(f"Intersection (Common): {common_elements}")
print(f"Union (Combined): {combined_elements}")

# Task 11: Homogeneous Arrays
number_array = array.array('i', [sys_config["vector_dim"], 100])
print(f"\nInteger Array: {number_array}")
try:
    number_array.append("invalid")
except TypeError as error_msg:
    print(f"Type Error: {error_msg}")

# Task 12: List Comprehensions
generated_list = [(x * base_val) for x in range(1, 6)]
filtered_list = [x for x in generated_list if x > 15]
print(f"\nGenerated Comprehension: {generated_list}")
print(f"Filtered Comprehension (Values > 15): {filtered_list}")

# Task 13: Double-Ended Queues (Deque)
data_queue = deque([sys_config["base_seed"], sys_config["vector_dim"]])
data_queue.append(100)
data_queue.appendleft(200)
print(f"\nDeque after appends: {data_queue}")
data_queue.popleft()
print(f"Final Deque: {data_queue}")

# Task 14: Fault-Tolerant Mapping (Defaultdict)
default_data = defaultdict(int)
default_data['active_key'] = sys_config["vector_dim"]
print(f"\nExisting Key Value: {default_data['active_key']}")
print(f"Missing Key Value (Auto-generated): {default_data['unknown_key']}")

