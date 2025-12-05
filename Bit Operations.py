val = 0xCAFE
is_three_on = (val & 0xF).bit_count() >= 3
reversed_bytes = ((val & 0xFF) << 8) | (val >> 8)
rotated_nibble = ((val & 0xF) << 12) | (val >> 4)
print(f"1. At least 3 LSB on: {is_three_on}")
print(f"2. Reversed Bytes:    {hex(reversed_bytes)}")
print(f"3. Rotated Nibble:    {hex(rotated_nibble)}") 