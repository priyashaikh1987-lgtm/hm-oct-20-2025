abc = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
character = input("Enter a character to see if it is an alphabet: ").lower()
if character in abc:
    print("That is a letter in the alphabet.")
else:
    print("That is not a letter in the alphabet.")
