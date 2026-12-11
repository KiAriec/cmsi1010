import sys


def move(n, source, destination, auxiliary):
    if n == 0:
        return 0

    move_count = move(n - 1, source, auxiliary, destination)
    print(f"Move disk {n} from {source} to {destination}")
    move_count += 1
    move_count += move(n - 1, auxiliary, destination, source)
    return move_count


try:
    if len(sys.argv) != 2:
        raise ValueError("Exactly one argument is required")
    if not sys.argv[1].isdigit():
        raise ValueError("The argument must be a positive integer")
    number_of_disks = int(sys.argv[1])
    if number_of_disks <= 1 or number_of_disks > 20:
        raise ValueError(
            "The argument must be between 1 and 20, inclusive")
    move_count = move(number_of_disks, "A", "B", "C")
    print(f"Total moves: {move_count}")
except ValueError as e:
    print(f"Error: {e}")