plugboard = {
    'A': 'M', 'M': 'A',
    'B': 'Z', 'Z': 'B',
    'C': 'R', 'R': 'C',
    'D': 'T', 'T': 'D',
    'E': 'K', 'K': 'E',
    'F': 'L', 'L': 'F',
    'G': 'X', 'X': 'G',
    'H': 'W', 'W': 'H',
    'I': 'U', 'U': 'I',
    'J': 'N', 'N': 'J',
    'O': 'P', 'P': 'O',
    'Q': 'S', 'S': 'Q',
    'Y': 'V', 'V': 'Y',
}
rotor_I   = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"
rotor_II  = "AJDKSIRUXBLHWTMCQGZNPYFVOE"
rotor_III = "BDFHJLCPRTXVZNYEIWGAKMUSQO"
reflector = "YRUHQSLDPXNGOKMIEBFZCWVJAT"

ROTOR_WIRINGS = {"I": rotor_I, "II": rotor_II, "III": rotor_III}  # added

def letter_to_num(c):
    return ord(c) - ord('A')
def num_to_letter(n):
    return chr(n % 26 + ord('A'))

def rotor_forward(wiring, letter, rotor_position, ring=0):  # added ring=0
    shifted_input = (letter_to_num(letter) + rotor_position - ring) % 26
    wired_output = letter_to_num(wiring[shifted_input])
    real_output = wired_output - rotor_position + ring
    return num_to_letter(real_output)

def rotor_backward(wiring, letter, rotor_position, ring=0):  # added ring=0
    shifted_input = (letter_to_num(letter) + rotor_position - ring) % 26
    wiring_as_numbers = []
    for c in wiring:
        wiring_as_numbers.append(letter_to_num(c))
    position_in_wiring = wiring_as_numbers.index(shifted_input % 26)
    real_output = position_in_wiring - rotor_position + ring
    return num_to_letter(real_output)

def enigma(letter, r1_pos, r2_pos, r3_pos):
    letter = plugboard.get(letter, letter)
    letter = rotor_forward(rotor_III, letter, r3_pos)
    letter = rotor_forward(rotor_II,  letter, r2_pos)
    letter = rotor_forward(rotor_I,   letter, r1_pos)
    #letter = reflector[letter_to_num(letter)]
    letter = rotor_backward(rotor_I,   letter, r1_pos)
    letter = rotor_backward(rotor_II,  letter, r2_pos)
    letter = rotor_backward(rotor_III, letter, r3_pos)
    letter = plugboard.get(letter, letter)
    return letter

def encode_message(message):
    encoded = ""
    r1_pos = 0
    r2_pos = 0
    r3_pos = 0
    for letter in message:
        encoded += enigma(letter, r1_pos, r2_pos, r3_pos)
        r3_pos += 1
        if r3_pos == 26:
            r3_pos = 0
            r2_pos += 1
        if r2_pos == 26:
            r2_pos = 0
            r1_pos += 1
    return encoded

def step_rotors(positions, rotor_wirings, rotor_notches):  # added
    p1, p2, p3 = list(positions)
    n2 = rotor_notches[1]
    n3 = rotor_notches[2]
    if num_to_letter(p2) == n2:
        p2 = (p2 + 1) % 26
        p1 = (p1 + 1) % 26
    elif num_to_letter(p3) == n3:
        p2 = (p2 + 1) % 26
    p3 = (p3 + 1) % 26
    return [p1, p2, p3]

def enigma_step(letter, rotor_wirings, positions, rings, reflector_str, plugboard_dict):  # added
    r1, r2, r3 = rotor_wirings
    p1, p2, p3 = positions
    ring1, ring2, ring3 = rings
    letter = plugboard_dict.get(letter, letter)
    letter = rotor_forward(r3, letter, p3, ring3)
    letter = rotor_forward(r2, letter, p2, ring2)
    letter = rotor_forward(r1, letter, p1, ring1)
    letter = reflector_str[letter_to_num(letter)]
    letter = rotor_backward(r1, letter, p1, ring1)
    letter = rotor_backward(r2, letter, p2, ring2)
    letter = rotor_backward(r3, letter, p3, ring3)
    letter = plugboard_dict.get(letter, letter)
    return letter

if __name__ == "__main__":
    message = input("Enter message: ").upper()
    print(encode_message(message))