"""
takes user input string - can have all characters ()
output should be alphanumeric only
"""

def cleanup(input) -> str:
    result = ""

    for char in input:
        if char.isalpha() or char.isdigit():
            result += char

    return result


inp = input()
r = cleanup(inp)
print(r)