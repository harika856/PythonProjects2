first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
fav_word = input("Enter your favorite word: ")
part1 = first_name[:3]
part2 = last_name[-3:]
symbol = "@" * 2
username = f"{part1.lower()}{symbol}{part2.upper()}_{fav_word[::-1]}"
print(f"\nGenerated Username: {username}")
print("\n--- String Method Demonstrations ---")
print(f"Uppercase version: {username.upper()}")
print(f"Lowercase version: {username.lower()}")
print(f"Replace '@' with '#': {username.replace('@', '#')}")
print(f"Reversed Username: {username[::-1]}")


text = first_name + last_name + fav_word
text_lower = text.lower()

vowels = "aeiou"
vowel_count = sum(1 for ch in text_lower if ch in vowels)
consonant_count = sum(1 for ch in text_lower if ch.isalpha() and ch not in vowels)

print("\n--- Text Analysis ---")
print(f"Total characters (excluding spaces): {len(text)}")
print(f"Vowels: {vowel_count}")
print(f"Consonants: {consonant_count}")


ratio = vowel_count / (consonant_count + 1)
print(f"Vowel-to-Consonant Ratio: {ratio:.2f}")

print("\nUsername generation and text analysis complete!")