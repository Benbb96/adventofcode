from python.download_input import get_input_content


def first(data):
    squares = []
    print(data)

    i = 0
    while i < len(data):
        row = data[i]
        print(row)
        j = 0
        while j < len(row):
            c = row[j]
            if c == '#':
                x = j + 1
                while x < len(row):
                    next_c = row[x]
                    if next_c == '#':
                        distance = x - j
                        target_line = i + distance
                        if target_line < len(data):
                            bottom_left = data[target_line][j]
                            bottom_right = data[target_line][x]
                            if bottom_left == '#' and bottom_right == '#':
                                squares.append(((i, j), (i, x), (target_line, j), (target_line, x)))
                    x += 1
            j += 1
        i += 1

    return len(squares)


def second(data):
    return 2


if __name__ == "__main__":
    content = get_input_content(__file__)
    test_input = '''##..#....#
##........
....#....#
#.........
...#.#.##.
.#........
...#.#....
#.......##
.....#..##
#.#..#...#
'''
    if test_input:
        content = test_input.splitlines()

    print(f'Le résultat de la première partie est :\n{first(content)}')

    print(f'Le résultat de la deuxième partie est :\n{second(content)}')
