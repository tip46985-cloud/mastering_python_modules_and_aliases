def reverse_string(s: str) -> str:
    return s[::-1] if s else ""

def capitalize_string(s: str) -> str:
    return " ".join(word.capitalize() for word in s.split()) if s else ""
