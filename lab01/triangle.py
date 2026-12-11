def print_triangle(character, lines):
    for count in range(1, lines + 2, 2):
        print(character * count)

print_triangle(character="@", lines=2)
print_triangle(character="&", lines=4)
print_triangle(character="o", lines=6)
