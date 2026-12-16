import time

from .generators import (
    generate_many_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from .sorting import insertion_sort, merge_sort


def measure(sort_function, data: list[int], repeats: int = 5) -> float:
    total = 0.0
    for _ in range(repeats):
        a = data.copy()
        start = time.perf_counter()
        sort_function(a)
        total += time.perf_counter() - start
    return total / repeats


def run_benchmark(
    generators,
    sizes: list[int],
    seed: int = 42,
    repeats: int = 5,
    insertion_max_size: int = 10_000,
) -> None:
    print("| Набор | Размер | insertion_sort, с | рост insertion | merge_sort, с | рост merge |")
    print("|---|---:|---:|---:|---:|---:|")
    for generate in generators:
        prev_ins: float | None = None
        prev_mrg: float | None = None
        for size in sizes:
            data = generate(size, seed)

            if size <= insertion_max_size:
                t_ins = measure(insertion_sort, data, repeats=repeats)
                ins_str = f"{t_ins:.6f}"
                ins_growth = f"{t_ins / prev_ins:.1f}x" if prev_ins and prev_ins > 0 else "—"
                prev_ins = t_ins
            else:
                ins_str = "skip (>10k)"
                ins_growth = "—"

            t_mrg = measure(merge_sort, data, repeats=repeats)
            mrg_str = f"{t_mrg:.6f}"
            mrg_growth = f"{t_mrg / prev_mrg:.1f}x" if prev_mrg and prev_mrg > 0 else "—"
            prev_mrg = t_mrg

            print(
                f"| {generate.__name__} | {size} | {ins_str} | {ins_growth} | {mrg_str} | {mrg_growth} |"
            )


if __name__ == "__main__":
    gs = [
        generate_many_duplicates,
        generate_nearly_sorted,
        generate_random,
        generate_reversed,
        generate_sorted,
    ]
    sz = [100, 1000, 10000, 100000]
    run_benchmark(gs, sz)