
text = input("Enter any text: ")

contains_alpha = any(char.isalpha() for char in text)

if contains_alpha:
    print("✅ The text contains at least one alphabet letter.")
else:
    print("❌ The text does NOT contain any alphabet letters")