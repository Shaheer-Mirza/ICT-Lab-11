student_name = input("\nEnter your name: ")
file_count = int(input("\nEnter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
print("Making a controlled merge conflict to test the merge conflict resolution process.")
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
#The upload speed is in Megabits per second
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8 # Convert MB to Megabits
transfer_seconds = round(total_megabits / upload_speed_mbps, 2)
transfer_minutes = round(transfer_seconds / 60, 2)

print("\nStudent:", student_name)
print("\nTotal storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)

print("\nBackup Copies:")
backup_copies = int(input("Enter number of backup copies: "))
total_backup_mb = round(total_mb * backup_copies, 2)
total_backup_gb = round(total_backup_mb / 1024, 2)
print("\nTotal backup storage (MB):", total_backup_mb)
print("Approx. total backup storage (GB):", total_backup_gb)
