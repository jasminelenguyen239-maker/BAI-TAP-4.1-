def shift_from_string(s):
    s = s.upper()
    total = sum((ord(ch) - ord('A') + 1) for ch in s if 'A' <= ch <= 'Z')
    return total % 26

def caesar_encrypt(plaintext, k):
    plaintext = plaintext.upper()
    res = []
    for ch in plaintext:
        if 'A' <= ch <= 'Z':
            idx = ord(ch) - ord('A')
            new_idx = (idx + k) % 26
            res.append(chr(new_idx + ord('A')))
        else:
            res.append(ch)
    return ''.join(res)

# Chạy thử
k_input = "STT"
k = shift_from_string(k_input)
plaintext = "NGUYENHUONG"
ciphertext = caesar_encrypt(plaintext, k)

print("k từ", k_input, "=", k)
print("Plaintext:", plaintext)
print("Ciphertext:", ciphertext)
