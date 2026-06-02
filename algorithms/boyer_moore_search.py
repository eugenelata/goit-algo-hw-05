def build_shift_table(pattern):

    table = {}
    length = len(pattern)

    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1

    return table


def boyer_moore_search(text, pattern):

    if not pattern:
        return 0

    shift_table = build_shift_table(pattern)

    pattern_length = len(pattern)
    text_length = len(text)

    index = 0

    while index <= text_length - pattern_length:

        pattern_index = pattern_length - 1

        while (
            pattern_index >= 0
            and text[index + pattern_index] == pattern[pattern_index]
        ):
            pattern_index -= 1

        if pattern_index < 0:
            return index

        bad_char = text[index + pattern_length - 1]

        index += shift_table.get(
            bad_char,
            pattern_length
        )

    return -1