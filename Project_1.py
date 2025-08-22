alphabets = "abcdefghijklmnopqrstuvwxyz"


def encrypted(word):
    new_word = ""
    encrypted_letters = []
    for letter in word:
        index = alphabets.find(letter)
        l1 = alphabets[(index + 3) % 26]
        encrypted_letters.append(l1)
    new_word = "".join(encrypted_letters)
    return new_word

print(encrypted("hey"))



def decrypted(word):
    decrypted_word = ""
    decrypted_letters = []
    for letter in word:
        index = alphabets.find(letter)
        l1 = alphabets[(index - 3) % 26]
        decrypted_letters.append(l1)
    decrypted_word = "".join(decrypted_letters)
    return decrypted_word

print(decrypted("khb"))