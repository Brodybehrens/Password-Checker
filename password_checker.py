
while True:
    password=input("Enter Password (Type 1 to quit): ")

    if password=="1":
        print("Exiting...")
        break


    has_upper=False
    has_lower=False
    has_special=False
    has_num=False
    good_length=len(password) >=8


    special_char="!@#$%^&*()+{}[]\,.<>?|\`~"

    for char in password:
        if char.isupper():
            has_upper=True
        elif char.islower():
            has_lower=True
        elif char in special_char:
            has_special=True
        elif char.isdigit():
            has_num=True
    
    total=sum([has_lower, has_num, has_special, has_upper, good_length])
    print(total)
    strength=""
    if total==5:
        strength="\033[32mStrong Password\033[0m"
    elif total>=3:
        strength="\033[33mModerate Strength\033[0m"
    else:
        strength="\033[31mWeak Password\033[0m"

    print(password)

    
    print(f"\nPassword Strength Check:")
    print(f"\nLength: {good_length}")
    print(f"Uppercase: {has_upper}")
    print(f"Lower: {has_lower}")
    print(f"Number: {has_num}")
    print(f"Special: {has_special}")
    print(f"{total}/5")
    print(f"Strength: {strength} ")

    