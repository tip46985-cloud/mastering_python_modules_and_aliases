import text_utils as tu

def main():
    s = input("Enter a string: ").strip()
    if not s:
        print("No input provided.")
        return
    print("Reversed:", tu.reverse_string(s))
    print("Capitalized:", tu.capitalize_string(s))

if __name__ == "__main__":
    main()
