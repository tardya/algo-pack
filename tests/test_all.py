import pytest

from algo_pack import (
    Stack,
    gcd_iterative,
    gcd_recursive,
    generate_many_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
    insertion_sort,
    merge_sort,
)


@pytest.mark.parametrize("sort_fn", [insertion_sort, merge_sort])
def test_sorting_edge_cases(sort_fn):
    assert sort_fn([]) == []

    assert sort_fn([-42]) == [-42]

    assert sort_fn([-20, -5, 0, 14, 99]) == [-20, -5, 0, 14, 99]
    assert sort_fn([99, 14, 0, -5, -20]) == [-20, -5, 0, 14, 99]

    src = [8, -33, 12, 8, -33, 0, 27, -1, 12]
    expected = [-33, -33, -1, 0, 8, 8, 12, 12, 27]
    assert sort_fn(src) == expected
    assert src == [8, -33, 12, 8, -33, 0, 27, -1, 12]


@pytest.mark.parametrize("sort_fn", [insertion_sort, merge_sort])
def test_sorting_invalid_type(sort_fn):
    with pytest.raises(TypeError):
        sort_fn({"a": 1})  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        sort_fn([10, False, 30])  # type: ignore[list-item]


@pytest.mark.parametrize("gcd_fn", [gcd_iterative, gcd_recursive])
def test_gcd_cases_and_errors(gcd_fn):
    assert gcd_fn(105, 35) == 35
    assert gcd_fn(-105, 35) == 35
    assert gcd_fn(105, -35) == 35
    assert gcd_fn(0, -29) == 29
    assert gcd_fn(0, 0) == 0

    with pytest.raises(TypeError):
        gcd_fn("12", 6)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        gcd_fn(True, 6)  # type: ignore[arg-type]


def test_stack_operations_and_empty_errors():
    s: Stack[str] = Stack()
    assert len(s) == 0
    assert bool(s) is False

    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()

    s.push("alpha")
    s.push("beta")
    assert len(s) == 2
    assert bool(s) is True
    assert s.peek() == "beta"
    assert s.pop() == "beta"
    assert s.pop() == "alpha"
    assert len(s) == 0
    assert bool(s) is False


@pytest.mark.parametrize(
    "gen_fn",
    [
        generate_random,
        generate_sorted,
        generate_reversed,
        generate_nearly_sorted,
        generate_many_duplicates,
    ],
)
def test_generators_reproducibility_and_sizes(gen_fn):
    for size in (0, 1, 85):
        a = gen_fn(size, seed=2026)
        b = gen_fn(size, seed=2026)
        assert len(a) == size
        assert a == b