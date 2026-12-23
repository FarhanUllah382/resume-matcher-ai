from src.matcher.data_gen import generate


def test_same_seed_same_bytes_and_counts(tmp_path):
    generate(tmp_path / "a", seed=42)
    generate(tmp_path / "b", seed=42)
    for name, count in [("candidates", 300), ("jobs", 60), ("outcomes", 1200)]:
        first = (tmp_path / "a" / f"{name}.jsonl").read_bytes()
        assert first == (tmp_path / "b" / f"{name}.jsonl").read_bytes()
        assert len(first.splitlines()) == count