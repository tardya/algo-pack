import random

def generate_random(size: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(-1000, 1000) for _ in range(size)]

def generate_sorted(size: int, seed: int | None = None) -> list[int]:
    return list(range(size))

def generate_reversed(size: int, seed: int | None = None) -> list[int]:
    return list(range(size, 0, -1))

def generate_nearly_sorted(size: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    data = list(range(size))
    if size > 1:
        swaps = max(1, size // 20)
        for _ in range(swaps):
            i = rng.randrange(size)
            j = rng.randrange(size)
            data[i], data[j] = data[j], data[i]
    return data

def generate_many_duplicates(size: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(-5, 5) for _ in range(size)]