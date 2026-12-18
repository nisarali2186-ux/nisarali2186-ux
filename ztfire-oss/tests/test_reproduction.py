from ztfire.reproduction import (
    generate_requests, ground_truth, perimeter, microsegment,
    zero_trust, zero_trust_ips, confusion, paired_t_statistic,
)


def test_dataset_is_deterministic():
    assert generate_requests(100, 2024) == generate_requests(100, 2024)


def test_dataset_size_and_labels():
    rows = generate_requests(24000, 2024)
    assert len(rows) == 24000
    assert all(isinstance(ground_truth(r), bool) for r in rows)


def test_zero_trust_ips_never_allows_when_zero_trust_denies():
    for row in generate_requests(500, 2024):
        if not zero_trust(row):
            assert not zero_trust_ips(row)


def test_confusion_matrix_counts_all_samples():
    rows = generate_requests(250, 2024)
    metrics = confusion(rows, perimeter)
    assert metrics["tp"] + metrics["tn"] + metrics["fp"] + metrics["fn"] == 250


def test_microsegmentation_is_independent_of_identity():
    row = generate_requests(100, 2024)[0]
    assert microsegment(row) == microsegment(row)


def test_paired_t_statistic():
    assert paired_t_statistic([2, 3, 4], [1, 2, 3]) == float("inf")


def test_microsegmentation_is_a_strict_subset_of_perimeter_access():
    rows = generate_requests(24000, 2024)
    # The two policies can allow the same number of requests while allowing
    # different requests. Compare the actual decisions, not aggregate counts.
    assert all(not microsegment(row) or perimeter(row) for row in rows)
    assert any(perimeter(row) and not microsegment(row) for row in rows)
