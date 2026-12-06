
import requests
import library_scraper as scraper


class FakeResponse:
    def __init__(self, html):
        self.text = html

    def raise_for_status(self):
        pass


def test_scrape_library_table(monkeypatch, tmp_path):
    html = """
    <table class="wikitable">
        <tr>
            <th>Country</th>
            <th>Library</th>
        </tr>
        <tr>
            <td>India</td>
            <td>National Library of India</td>
        </tr>
        <tr>
            <td>France</td>
            <td>National Library of France</td>
        </tr>
    </table>
    """

    monkeypatch.chdir(tmp_path)

    monkeypatch.setattr(
        scraper.requests,
        "get",
        lambda *args, **kwargs: FakeResponse(html)
    )

    result = scraper.scrape_library_tables()

    assert len(result) == 1
    assert len(result[0]) == 2
    assert "Country" in result[0].columns
    assert (tmp_path / "library_table_1.csv").exists()


def test_no_tables_found(monkeypatch):
    html = "<html><body><p>No tables here</p></body></html>"

    monkeypatch.setattr(
        scraper.requests,
        "get",
        lambda *args, **kwargs: FakeResponse(html)
    )

    result = scraper.scrape_library_tables()

    assert result == []


def test_website_connection_error(monkeypatch):
    def raise_error(*args, **kwargs):
        raise requests.exceptions.Timeout("Connection timed out")

    monkeypatch.setattr(
        scraper.requests,
        "get",
        raise_error
    )

    result = scraper.scrape_library_tables()

    assert result == []
