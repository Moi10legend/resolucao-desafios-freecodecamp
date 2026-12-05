def is_mirror_image(s1: str, s2: str) -> bool:
    symetric_charaters = "WTYUIOHAXVMwoxv08=+:|-_*^!. "
    inverted_string = []

    mirror_map = {
        '[':']', ']':'[',
        '{':'}', '}':'{',
        '<':'>', '>':'<',
        'b':'d', 'd':'b',
        'p':'q', 'q':'p',
        '(':')', ')':'(',
    }
    
    for char in symetric_charaters:
        mirror_map[char] = char

    if len(s1) != len(s2):
        return False

    for char in reversed(s1):
        if char not in mirror_map:
            return False
        
        inverted_string.append(mirror_map[char])
   
    return  "".join(inverted_string) == s2
        

print(is_mirror_image("bad", "bad"))