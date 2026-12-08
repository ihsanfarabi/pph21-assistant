from datetime import date

from pph21.clauses import load_clauses, split_ayat, valid_clauses


def sources(period):
    return {clause.source for clause in valid_clauses(period)}


def test_every_article_is_present():
    clauses = load_clauses()
    expected = {
        "pmk-250-2008": range(1, 4),
        "pmk-252-2008": range(1, 26),
        "pmk-101-2016": range(1, 6),
        "uu-7-2021": [17],
        "pmk-168-2023": range(1, 26),
        "pp-58-2023": range(1, 6),
    }
    expected_ids = {f"{source}/{number}" for source, numbers in expected.items() for number in numbers}
    assert {clause.id for clause in clauses} == expected_ids
    assert len(clauses) == len(expected_ids)
    for clause in clauses:
        assert clause.text.strip()
        assert clause.id == f"{clause.source}/{clause.article}"
        if clause.url.endswith(".pdf"):
            assert clause.page and clause.page >= 1
        else:
            assert clause.page is None


def test_only_rules_in_force_are_returned():
    always = {"uu-7-2021", "pmk-101-2016"}
    assert sources(date(2023, 12, 1)) == always | {"pmk-252-2008", "pmk-250-2008"}
    assert sources(date(2024, 1, 1)) == always | {"pmk-168-2023", "pp-58-2023"}


def test_no_gap_when_a_rule_is_replaced():
    # JDIH mencatat PMK 252/2008 berakhir 29 Desember 2023. Penggantinya berlaku 1 Januari 2024.
    assert "pmk-252-2008" in sources(date(2023, 12, 31))


def clause(cid):
    return next(c for c in load_clauses() if c.id == cid)


def test_article_without_paragraphs_is_one_chunk():
    assert len(split_ayat(clause("pmk-101-2016/1"))) == 1


def test_paragraph_marker_only_counts_at_line_start():
    chunks = split_ayat(clause("pmk-168-2023/8"))
    assert len(chunks) == 5
    assert "ayat (1) huruf a" in chunks[1]


def test_chunks_keep_all_text():
    for c in load_clauses():
        prefix = f"Pasal {c.article}\n"
        chunks = split_ayat(c)
        assert all(chunk.startswith(prefix) for chunk in chunks)
        assert "".join(chunk.removeprefix(prefix) for chunk in chunks) == c.text


def test_lettered_paragraphs_stay_with_the_numbered_paragraph_before_them():
    """Known limit: only numeric markers such as (2) start a chunk, so (2a) joins chunk (2)."""
    chunks = split_ayat(clause("uu-7-2021/17"))
    lettered = [chunk for chunk in chunks if "\n(2a) " in chunk]
    assert len(lettered) == 1
    assert lettered[0].startswith("Pasal 17\n(2) ")
