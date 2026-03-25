from itertools import permutations

ROTOR_WIRINGS = {
    "I":   "EKMFLGDQVZNTOWYHXUSPAIBRCJ",
    "II":  "AJDKSIRUXBLHWTMCQGZNPYFVOE",
    "III": "BDFHJLCPRTXVZNYEIWGAKMUSQO",
    "IV":  "ESOVPZJAYQUIRHXLNFTGKDCMWB",
    "V":   "VZBRGITYUPSDNHLXAWMJQOFECK",
}

REFLECTORS = {
    "UKW-A": "EJMZALYXVBWFCRQUONTSPIKHGD",
    "UKW-B": "YRUHQSLDPXNGOKMIEBFZCWVJAT",
    "UKW-C": "FVPJIAOYEDRZXWGCTKUQSBNMHL",
}

def l2n(c): return ord(c) - 65
def n2l(n): return chr(n % 26 + 65)

def rotor_forward(wiring, letter, pos, ring=0):
    i = (l2n(letter) + pos - ring) % 26
    return n2l(l2n(wiring[i]) - pos + ring)

def rotor_backward(wiring, letter, pos, ring=0):
    target = (l2n(letter) + pos - ring) % 26
    i = next(j for j, c in enumerate(wiring) if l2n(c) == target % 26)
    return n2l(i - pos + ring)

def step_rotors(positions):
    p1, p2, p3 = positions
    p3 += 1
    if p3 == 26:
        p3 = 0
        p2 += 1
    if p2 == 26:
        p2 = 0
        p1 += 1
    if p1 == 26:
        p1 = 0
    return [p1, p2, p3]

def enigma_letter(ch, wirings, pos, reflector):
    r1w, r2w, r3w = wirings
    p1,  p2,  p3  = pos
    ch = rotor_forward(r3w, ch, p3)
    ch = rotor_forward(r2w, ch, p2)
    ch = rotor_forward(r1w, ch, p1)
    ch = reflector[l2n(ch)]
    ch = rotor_backward(r1w, ch, p1)
    ch = rotor_backward(r2w, ch, p2)
    ch = rotor_backward(r3w, ch, p3)
    return ch

def decrypt(ciphertext, r_names, r_start, ref_name):
    wirings = [ROTOR_WIRINGS[n] for n in r_names]
    ref     = REFLECTORS[ref_name]
    pos     = list(r_start)
    out     = []
    for ch in ciphertext:
        pos = step_rotors(pos)
        out.append(enigma_letter(ch, wirings, pos, ref))
    return "".join(out)

def valid_crib_offsets(ciphertext, crib):
    valid = []
    for offset in range(len(ciphertext) - len(crib) + 1):
        window = ciphertext[offset : offset + len(crib)]
        if not any(crib[i] == window[i] for i in range(len(crib))):
            valid.append(offset)
    return valid

def bombe(ciphertext, crib):
    crib       = crib.upper().replace(" ", "")
    ciphertext = ciphertext.upper().replace(" ", "")

    offsets      = valid_crib_offsets(ciphertext, crib)
    rotor_combos = list(permutations(ROTOR_WIRINGS.keys(), 3))
    ref_list     = list(REFLECTORS.keys())
    total        = len(rotor_combos) * len(ref_list) * 26**3
    stops        = []
    checked      = 0

    if not offsets:
        return [], offsets

    for r_names in rotor_combos:
        for ref_name in ref_list:
            for r1 in range(26):
                for r2 in range(26):
                    for r3 in range(26):
                        plain = decrypt(ciphertext, r_names, (r1, r2, r3), ref_name)
                        for offset in offsets:
                            if plain[offset : offset + len(crib)] == crib:
                                stops.append({
                                    "rotors":    r_names,
                                    "reflector": ref_name,
                                    "start":     (n2l(r1), n2l(r2), n2l(r3)),
                                    "offset":    offset,
                                    "plaintext": plain,
                                })
            checked += 26**3
 
    print(" " * 50, end="\r")
    return stops, offsets

if __name__ == "__main__":
    ciphertext = input("ciphertext: ").strip().upper()
    crib       = input("crib: ").strip().upper()

    result = bombe(ciphertext, crib)
    stops, offsets = result if isinstance(result, tuple) else (result, [])

    if not offsets:
        print("crib impossible")
    elif not stops:
        print("no stops found")
    else:
        for i, s in enumerate(stops, 1):
            r = s["rotors"]
            print(f"\nstop #{i}")
            print(f"  rotors    {r[0]}-{r[1]}-{r[2]}")
            print(f"  reflector {s['reflector']}")
            print(f"  plaintext {s['plaintext']}")