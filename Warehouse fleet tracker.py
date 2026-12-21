# ==========================================
# AUTONOMOUS WAREHOUSE FLEET TRACKER
# ==========================================

def clean_sensor_noise(distance_stream):
    # TODO: Implement your in-place slow/fast pointer duplicate removal

    if not distance_stream:
        return distance_stream

    slow = 0
    for fast in range(1, len(distance_stream)):

        if distance_stream[slow] != distance_stream[fast]:
            slow += 1

        distance_stream[slow] = distance_stream[fast]
    del distance_stream[slow + 1:]
    return distance_stream


def sort_priority_packages(package_ids):
    # TODO: Implement your even/odd parity sorting algorithm

    left = 0
    right = len(package_ids) - 1

    while left < right:
        if package_ids[left] % 2 == 0:
            left += 1

        elif package_ids[right] % 2 != 0:
            right -= 1

        else:
            package_ids[left], package_ids[right] = package_ids[right], package_ids[left]
            left += 1
            right -= 1

    return package_ids

def verify_sensor_intersection(cam1_barcodes, cam2_barcodes):
    # TODO: Implement your fast Hash Map lookup to find matches
    
    seen = set(cam1_barcodes)
    results = []
    
    for barcode in cam2_barcodes:
        
        if barcode in seen:
            results.append(barcode)
        
            seen.remove(barcode)
            
    return results

def decode_diagnostic_signal(raw_text):
    # TODO: Implement your data cleaning and palindrome checker
   cleaned_str = ''
    for char in raw_text:
        if char.isalnum():
            cleaned_str += char.lower()

    left = 0
    right = len(cleaned_str) - 1

    while left < right:
        if cleaned_str[left] != cleaned_str[right]:
            return False
        left += 1
        right -= 1
            
    return True
            



# ==========================================
# SIMULATION TESTING SUITE
# ==========================================
if __name__ == "__main__":
    print("--- Running Warehouse Diagnostics ---")
    
    # Test Module 1
    raw_lidar = [1.2, 1.2, 1.2, 3.5, 5.4, 5.4, 5.4]
    print("Cleaned Lidar:", clean_sensor_noise(raw_lidar))
    
    # Test Module 2
    incoming_cargo = [3, 8, 5, 12, 7, 4, 9]
    print("Sorted Priority Cargo:", sort_priority_packages(incoming_cargo))
    
    # Test Module 3
    left_eye = [101, 102, 105, 108]
    right_eye = [102, 104, 108, 109]
    print("Verified Inventory:", verify_sensor_intersection(left_eye, right_eye))
    
    # Test Module 4
    messy_signal = "A system log: 121 :gol metsys A"
    print("Is Signal Valid?", decode_diagnostic_signal(messy_signal))
