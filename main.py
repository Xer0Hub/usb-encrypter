#All required dependencies
import pyAesCrypt
import os
from dotenv import load_dotenv

load_dotenv()

#Set buffer size
buffer_size = 64 * 1024 # 64kb
# Grab password
password = os.getenv("PASSWORD")

# Set targets
usb_mount = input("Please drive location, example 'E' - This will be what gets encrypted so BE CAREFUL: ").upper()
usb_path = f"{usb_mount}:"
# Uncomment me if you'd like to test a directory and don't have a mounted drive
# usb_path = r"C:\path\to\your\test folder"

user_choice = input("Encrypt or decrypt this location? Enter 'E' or 'D': ").upper()
valid_choice = False

print(user_choice)
print(usb_path)
print(os.listdir(usb_path))

while valid_choice == False:
    if user_choice == 'E':
        #Encrypt the files
        user_check = input(f"About to encrypt the following files/directories {os.listdir(usb_path)} directory. CONFIRM with 'y': ")
        if user_check == 'y':
            for filename in os.listdir(usb_path):
                full_path = os.path.join(usb_path, filename)
                if os.path.isfile(full_path):
                    encrypted_path = full_path + ".aes"
                    pyAesCrypt.encryptFile(full_path, encrypted_path, password, buffer_size)
                    os.remove(full_path)
                    valid_choice == True
            else:
                break

    elif user_choice == 'D':
        #Have a decryption key
        enter_password = input("Please input decryption key: ")
        if enter_password == password:
            for filename in os.listdir(usb_path):
                if filename.endswith(".aes"):
                    encrypted_path = os.path.join(usb_path, filename)
                    decrypted_path = encrypted_path[:-4] #Removes the .aes
                    try:
                        pyAesCrypt.decryptFile(encrypted_path, decrypted_path, password, buffer_size)
                        os.remove(encrypted_path)
                        valid_choice = False
                        break

                    except ValueError:
                        print(f"Wrong password for {filename}")

            print("Decryption complete!")
            break
        else:
            print("Sorry, incorrect password.")