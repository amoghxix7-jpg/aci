def very_short(h):
    return max(0, min(1, (150 - h) / 20))

def short(h):
    return max(0, min(1, (h - 140) / 20) * min(1, (160 - h) / 20))  

def normal(h):
    return max(0, min(1, (h - 150) / 30) * min(1, (180 - h) / 30))

def tall(h):
    return max(0, min(1, (h - 170) / 20) * min(1, (190 - h) / 20))

def very_tall(h):
    return max(0, (h - 180) / 20)

heights_to_check = [140, 160, 175, 185, 200]

print(f"{'Height (cm)':<12}{'Very Short':<12}{'Short':<12}{'Normal':<12}{'Tall':<12}{'Very Tall':<12}")

for height in heights_to_check:
    vs = very_short(height)
    s = short(height)
    n = normal(height)
    t = tall(height)
    vt = very_tall(height)
    
    print(f"{height:<12}{vs:<12.2f}{s:<12.2f}{n:<12.2f}{t:<12.2f}{vt:<12.2f}")