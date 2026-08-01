import hashlib

while True:
    print("\n1. MD5")
    print("2. SHA1")
    print("3. SHA256")
    print("4. Exit")
    choice = input()
    if choice == "1":
        user_password_hash = input("Ctrlv a hash: ")
        with open("wordlist.txt", "r") as file:
            found = False
            for line in file:
                password = line.strip()
                hashed_password = hashlib.md5(password.encode()).hexdigest()
                if hashed_password == user_password_hash:
                    found = True
                    print("Совпало: ", password)
                    break
            if not found:
                print("password not found")
    elif choice == "2":
        user_password_hash = input("Ctrlv a hash: ")
        with open("wordlist.txt", "r") as file:
            found = False
            for line in file:
                password = line.strip()
                hashed_password = hashlib.sha1(password.encode()).hexdigest()
                if hashed_password == user_password_hash:
                    found = True
                    print("Совпало: ", password)
                    break
                if not found:
                    print("password not found")
    elif choice == "3":
            user_password_hash = input("Ctrlv a hash: ")
            with open("wordlist.txt", "r") as file:
                found = False
                for line in file:
                    password = line.strip()
                    hashed_password = hashlib.sha256(password.encode()).hexdigest()
                    if hashed_password == user_password_hash:
                        found = True
                        print("Совпало: ", password)
                        break
                    if not found:
                        print("password not found")
    elif choice == "4":
        print("Bye")
        break
    else:
        print("1,2,3,4")