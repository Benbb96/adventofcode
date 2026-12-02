from python.download_input import get_input_content


def first(data):
    sum = 0
    for line in data:
        print(line)
        numbers = [int(c) for c in line]

        max_char = max(numbers)
        if line.count(str(max_char)) > 1:
            sum += int(f'{max_char}{max_char}')
        else:
            index_of_max = numbers.index(max_char)
            if index_of_max == len(line) - 1:
                found = int(f'{max(numbers[:index_of_max])}{max_char}')
            else:
                found = int(f'{max_char}{max(numbers[index_of_max + 1:])}')
            sum += found

    return sum


def second(data):
     sum = 0
     for line in data:
        print(line)
        numbers = [int(c) for c in line]

        # init
        n = 12
        found = ''
        i = 0
        while n > 0:
            window = numbers[i:len(numbers) - n + 1]
            max_char = max(window)
            found += str(max_char)
            i = numbers.index(max_char, i) + 1
            n -= 1
        print(found)
        print()
        sum += int(found)

     return sum


if __name__ == "__main__":
    content = [line.strip() for line in get_input_content(__file__)]
    test_input = '''987654321111111
811111111111119
234234234234278
818181911112111'''
    # if test_input:
    #     content = test_input.split('\n')

    print(f'Le résultat de la première partie est :\n{first(content)}')

    print(f'Le résultat de la deuxième partie est :\n{second(content)}')
