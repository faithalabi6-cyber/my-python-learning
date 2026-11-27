def count_letters(text):
    consonant = 0
    vowels = 0
    for ch in text.lower():
        if "a" <= ch <= "z":
            if ch in("a", "e", "i", "o", "u"):
                vowels += 1
            else:
                consonant += 1
    return (vowels, consonant)


print(count_letters("Hello, World 123") )
print(count_letters("AEIOU") )
print(count_letters("rhythm"))         # → (0, 6)
print(count_letters("")      )



