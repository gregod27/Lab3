import sys

# Частоти  A..Z, %
FREQ = [8.08, 1.67, 3.18, 3.99, 12.56, 2.17, 1.80, 5.27, 7.24, 0.14, 0.63, 4.04, 2.60,
        7.38, 7.47, 1.91, 0.09, 6.42, 6.59, 9.15, 2.79, 1.00, 1.89, 0.21, 1.65, 0.07]


def find_shift(text):
    """Повертає зсув шифрування (0..25) за критерієм хі-квадрат."""
    counts = [0] * 26
    for ch in text:
        if ch.isascii() and ch.isalpha():
            counts[ord(ch.lower()) - ord('a')] += 1

    total = sum(counts)
    if total == 0:
        return 0

    def chi_square(shift):
        score = 0.0
        for i in range(26):
            expected = total * FREQ[i] / 100
            observed = counts[(i + shift) % 26]
            score += (observed - expected) ** 2 / expected
        return score

    return min(range(26), key=chi_square)


def decrypt(text, shift):
    result = []
    for ch in text:
        if ch.isascii() and ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            ch = chr((ord(ch) - base - shift) % 26 + base)
        result.append(ch)
    return ''.join(result)


def main():
    text = sys.stdin.read()
    sys.stdout.write(decrypt(text, find_shift(text)))


if __name__ == "__main__":
    main()
