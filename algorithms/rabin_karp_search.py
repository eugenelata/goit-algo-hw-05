def rabin_karp_search(text, pattern):

    if not pattern:
        return 0

    pattern_length = len(pattern)
    text_length = len(text)

    if pattern_length > text_length:
        return -1

    base = 256
    modulus = 101

    pattern_hash = 0
    window_hash = 0

    highest_power = 1

    for _ in range(pattern_length - 1):
        highest_power = (highest_power * base) % modulus

    for index in range(pattern_length):

        pattern_hash = (
            base * pattern_hash + ord(pattern[index])
        ) % modulus

        window_hash = (
            base * window_hash + ord(text[index])
        ) % modulus

    for index in range(text_length - pattern_length + 1):

        if pattern_hash == window_hash:

            if text[index:index + pattern_length] == pattern:
                return index

        if index < text_length - pattern_length:

            window_hash = (
                base * (
                    window_hash
                    - ord(text[index]) * highest_power
                )
                + ord(text[index + pattern_length])
            ) % modulus

            if window_hash < 0:
                window_hash += modulus

    return -1