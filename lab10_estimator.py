# Name: Dheya Al-falahi
# Course: CS-117 - Lab 10: Digital File Storage & Transfer Estimator

print("--- Storage Estimator v1.1 ---")
# 1. Input section: Collect data from the user and convert numeric values
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))

# 2. Processing section: Calculate storage and ideal transfer time
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

# Calculate storage including backup copies (Optional Challenge)
total_copies = 1 + number_of_backup_copies
total_storage_mb = total_mb * total_copies
total_storage_gb = total_storage_mb / 1024

# Convert Megabytes (MB) to Megabits (Mb) and compute transfer time
total_megabits = total_storage_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# 3. Output section: Display the results
print("\n--- Storage & Transfer Summary ---")
print("Student:", student_name)
print("Total storage for 1 copy (MB):", total_mb)
print("Total storage for 1 copy (GB):", round(total_gb, 2))
print("Total storage with backups (MB):", total_storage_mb)
print("Approx. total storage with backups (GB):", total_storage_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
