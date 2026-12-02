from python.download_input import get_input_content

pattern = 'roygbv'


def first(data):
    distance = 0
    position = 0

    for next_target in data:
        target_pos = pattern.index(next_target)
        if target_pos > position:
            distance += target_pos -position
        else:
            distance += target_pos + len(pattern) - position
        position = target_pos

    return distance


def second(data):
    distance = 0

    a = []
    for p in pattern:
        a.append(data.count(p))

    new_data = ''.join([c * a[i] for i, c in enumerate(pattern)])
    print(f'new_data: {new_data}')
    return first(new_data)


if __name__ == "__main__":
    content = get_input_content(__file__, False)
    test_input = '''rybryb'''
    if test_input:
        content = test_input

    print(f'Le résultat de la première partie est :\n{first(content)}')

    print(f'Le résultat de la deuxième partie est :\n{second(content)}')
