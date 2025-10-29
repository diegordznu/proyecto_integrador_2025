def normalize_isbn(s):
    if not s:
        return ""
    return s.replace("-", "").replace(" ", "").upper()

def is_valid_isbn10(s):
    s = normalize_isbn(s)
    if len(s) != 10:
        return False
    total = 0
    for i, ch in enumerate(s):
        if ch == "X" and i == 9:
            val = 10
        elif ch.isdigit():
            val = int(ch)
        else:
            return False
        total += val * (10 - i)
    return total % 11 == 0
