from kali_remote import KaliClient

# Use the IP that your server showed: http://10.0.2.15:5000
kali = KaliClient("http://10.135.39.136:5000")

print("Running command: whoami")
print(kali.run_command("whoami"))

print("\nCreating file...")
kali.create_file("/home/kali/from_windows.txt", "Hello from Windows!")

print("\nReading file content:")
print(kali.read_file("/home/kali/from_windows.txt"))

print("\nCreating directory...")
print(kali.make_directory("/home/kali/testfolder"))
