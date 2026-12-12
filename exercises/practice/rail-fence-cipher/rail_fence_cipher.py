from itertools import cycle, islice

def _bounce_sequence(length: int, rails: int) -> list[int]:
    """Return rail indices for each character position in a zig-zag pattern."""
    period = list(range(rails)) + list(range(rails-2, 0, -1))
    return list(islice(cycle(period), length))

def encode(message: str, rails: int) -> str:
    """Encode a message using a rail fence cipher."""
    text = "".join(message.split())
    rail_seq = _bounce_sequence(len(text), rails)
    positions = [[] for _ in range(rails)]

    for char, rail in zip(text, rail_seq):
        positions[rail].append(char)

    return "".join("".join(row) for row in positions)

def decode(encoded_message: str, rails: int) -> str:
    """Decode a rail fence ciphertext back into its original sequence."""
    length = len(encoded_message)
    rail_seq = _bounce_sequence(length, rails)
    positions_idx = [[] for _ in range(rails)]

    for i, rail in enumerate(rail_seq):
        positions_idx[rail].append(i)
        
    text_idx = [i for row in positions_idx for i in row]
    text = [None] * length

    for char, i in zip(encoded_message, text_idx):
        text[i] = char

    return "".join(text)
