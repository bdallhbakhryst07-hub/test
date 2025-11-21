import os
def encrypt(message, key):
     letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:',.<>?/`~"
     translated = ''
     message = message.upper()
     for char in message: 
        if char in letters: 
            index = letters.find(char) 
            index = (index + key) % len(letters) 
            translated += letters[index] 
        else: 
            translated += char 
     return translated
def decrypt(message, key): 
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:',.<>?/`~" 
    translated = '' 
    message = message.upper() 
    for char in message: 
        if char in letters: 
            index = letters.find(char) 
            index = (index - key) % len(letters) 
            translated += letters[index]
        else: 
            translated += char 
    return translated 
        
print("===== Simple Encryption System =====")
print("1) Encrypt a message")
print("2) Decrypt a message")
choice = input("Choose an option (1 or 2): ").strip() 
if choice == "1": 
    if os.path.exists("message.txt"): 
        with open("message.txt", "r", encoding="utf-8") as f: 
            message = f.read().strip() 
            print("Message loaded from message.txt") 
    else: 
        message = input("Enter the message to encrypt: ") 
        with open("message.txt", "w", encoding="utf-8") as f: 
            f.write(message) 
            print("Message saved to message.txt")
    key = int(input("Enter the key (integer): "))
    encrypted_message = encrypt(message, key)
    with open("encrypted.txt", "w", encoding="utf-8") as f: 
        f.write(encrypted_message) 
    print("\nMessage encrypted successfully!") 
    print("Encrypted message saved to encrypted.txt")
    print("Encrypted text:\n", encrypted_message)
                
elif choice == "2": 
    if os.path.exists("encrypted.txt"): 
        with open("encrypted.txt", "r", encoding="utf-8") as f: 
            encrypted_message = f.read().strip() 
            print("Encrypted message loaded from encrypted.txt") 

    else: 
        encrypted_message = input("Enter the encrypted message: ")
    key = int(input("Enter the key used for encryption: ")) 
    decrypted_message = decrypt(encrypted_message, key)
    with open("decrypted.txt", "w", encoding="utf-8") as f:
        f.write(decrypted_message) 
    print("\nMessage decrypted successfully!") 
    print("Decrypted message saved to decrypted.txt")
    print("Decrypted text:\n", decrypted_message)

else: print("Invalid choice. Please select 1 or 2.")