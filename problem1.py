def count_vowels_and_consonants(text: str) -> dict:
    vowels = "aeiou"
    result = {"unli": 0, "undosh": 0}

    for char in text.lower():
        if char.isalpha():
            if char in vowels:
                result["unli"] += 1
            else:
                result["undosh"] += 1

    return result

print(count_vowels_and_consonants("Salom Dunyo!"))