import numpy as np
import string

def create_tabula_recta():
    # call in the list of uppercase letters
    letters = list(string.ascii_uppercase)
    lookup_dict = {letter: index for index, letter in enumerate(letters)}

    # create an empty 26x26 array 
    table = np.empty([26, 26], dtype=str)

    # fill the array with the alphabet to make the tabula recta
    for i in range(26):
        for j in range(26):
            table[i, j] = letters[(i + j) % 26]
    
    return table, lookup_dict, letters

def process_text(content, keyword, table, lookup_dict, letters, mode='encrypt'):
    count_1 = len(content)
    count_2 = len(keyword)
    
    cipher = []  # List to store processed letters
    punctuation_positions = []  # List to store (position, punctuation) tuples
    signs = [",", "?", "!", "."]

    # First pass: collect punctuation positions and process letters
    keyword_index = 0  # Track keyword position separately
    for i in range(count_1):
        letter = content[i]
        if letter == " ":
            continue  # skip spaces
        elif letter in signs:
            punctuation_positions.append((len(cipher), letter))  # Store position in cipher and punctuation
            continue
        
        # Process the letter
        if mode == 'encrypt':
            r = lookup_dict[letter.upper()]
            c = lookup_dict[keyword[keyword_index % count_2].upper()]
            processed_letter = table[r, c]
        else:  # decrypt
            # For decryption, we need to find the row that gives us the original letter
            c = lookup_dict[keyword[keyword_index % count_2].upper()]
            target_letter = letter.upper()
            # Find the row that contains our target letter in the keyword's column
            for r in range(26):
                if table[r, c] == target_letter:
                    processed_letter = letters[r]
                    break
        
        cipher.append(processed_letter)
        keyword_index += 1

    # Build final result with punctuation
    result = []
    cipher_index = 0
    for i in range(len(cipher) + len(punctuation_positions)):
        # Check if there's punctuation at this position
        if punctuation_positions and punctuation_positions[0][0] == i:
            result.append(punctuation_positions[0][1])
            punctuation_positions.pop(0)
        else:
            result.append(cipher[cipher_index])
            cipher_index += 1

    return "".join(result).lower()

def main():
    # Create the tabula recta and lookup dictionary
    table, lookup_dict, letters = create_tabula_recta()
    
    # Get mode from user
    while True:
        mode = input("Enter mode (encrypt/decrypt): ").lower()
        if mode in ['encrypt', 'decrypt']:
            break
        print("Invalid mode. Please enter 'encrypt' or 'decrypt'")
    
    # Get inputs
    keyword = str(input("Enter keyword: "))
    if mode == 'encrypt':
        content = str(input("Enter message to encrypt (no numbers please): "))
    else:
        content = str(input("Enter message to decrypt: "))
    
    # Process the text
    result = process_text(content, keyword, table, lookup_dict, letters, mode)
    print(f"\n{mode.capitalize()}ed result: {result}")
