def compute_lps(pattern):

    lps = [0] * len(pattern)

    length = 0
    index = 1

    while index < len(pattern):

        if pattern[index] == pattern[length]:

            length += 1
            lps[index] = length
            index += 1

        else:

            if length != 0:
                length = lps[length - 1]

            else:
                lps[index] = 0
                index += 1

    return lps


def kmp_search(text, pattern):

    if not pattern:
        return 0

    lps = compute_lps(pattern)

    text_index = 0
    pattern_index = 0

    while text_index < len(text):

        if text[text_index] == pattern[pattern_index]:

            text_index += 1
            pattern_index += 1

        if pattern_index == len(pattern):
            return text_index - pattern_index

        elif (
            text_index < len(text)
            and text[text_index] != pattern[pattern_index]
        ):

            if pattern_index != 0:
                pattern_index = lps[pattern_index - 1]

            else:
                text_index += 1

    return -1