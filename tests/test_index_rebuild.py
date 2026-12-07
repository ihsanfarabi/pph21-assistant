from dataclasses import replace
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from pph21 import azure
from pph21.clauses import load_clauses


@pytest.fixture
def client(monkeypatch):
    client = Mock()
    documents = {}

    def upload(rows):
        documents.update((row["id"], row) for row in rows)
        return [SimpleNamespace(key=row["id"], succeeded=True) for row in rows]

    def search(text, *, select, order_by, top, skip):
        assert (text, select, order_by) == ("*", ["id"], ["id asc"])
        return [{"id": key} for key in sorted(documents)[skip:skip + top]]

    def delete(rows):
        for row in rows:
            del documents[row["id"]]
        return [SimpleNamespace(key=row["id"], succeeded=True) for row in rows]

    client.upload_documents.side_effect = upload
    client.search.side_effect = search
    client.delete_documents.side_effect = delete
    monkeypatch.setenv("AZURE_SEARCH_ENDPOINT", "https://example.invalid")
    monkeypatch.setattr(azure, "SearchIndexClient", Mock())
    monkeypatch.setattr(azure, "_credential", Mock())
    monkeypatch.setattr(azure, "search_client", lambda index: client)
    monkeypatch.setattr(azure, "_embed", lambda texts: [[0.0] for text in texts])
    return client


@pytest.mark.parametrize("index", ["pasal", "ayat"])
def test_rebuild_removes_only_obsolete_keys(client, index):
    first, second = load_clauses()[:2]
    if index == "ayat":
        before = [replace(first, text="(1) A\n(2) B")]
        stale = f"{azure._key(first.id)}-2"
    else:
        before = [first, second]
        stale = azure._key(second.id)
    after = [replace(first, text="(1) Updated")]

    azure._build_index(index, before)
    client.delete_documents.assert_not_called()
    azure._build_index(index, after)
    client.delete_documents.assert_called_once_with([{"id": stale}])
    azure._build_index(index, after)
    assert client.delete_documents.call_count == 1


def test_failed_upload_skips_cleanup(client):
    client.upload_documents.side_effect = None
    client.upload_documents.return_value = [SimpleNamespace(key="failed-key", succeeded=False)]
    with pytest.raises(RuntimeError, match="failed-key"):
        azure._build_index("pasal", load_clauses()[:1])
    client.search.assert_not_called()
    client.delete_documents.assert_not_called()


def test_cleanup_reads_all_pages_before_deleting(client):
    stale = [{"id": f"old-{n:04}"} for n in range(1001)]
    client.upload_documents(stale)
    azure._build_index("pasal", load_clauses()[:1])
    batches = [call.args[0] for call in client.delete_documents.call_args_list]
    assert [len(batch) for batch in batches] == [1000, 1]
    assert [row for batch in batches for row in batch] == stale


def test_failed_delete_reports_the_key(client):
    first, second = load_clauses()[:2]
    azure._build_index("pasal", [first, second])
    client.delete_documents.side_effect = None
    stale = azure._key(second.id)
    client.delete_documents.return_value = [SimpleNamespace(key=stale, succeeded=False)]
    with pytest.raises(RuntimeError, match=stale):
        azure._build_index("pasal", [first])


def test_rebuild_rejects_an_unmanaged_index(client):
    with pytest.raises(ValueError):
        azure._build_index("other", load_clauses()[:1])
    client.upload_documents.assert_not_called()
    client.delete_documents.assert_not_called()
