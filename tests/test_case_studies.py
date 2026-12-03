"""Checks for the portfolio case studies and their evidence links."""


def test_project_case_studies_link_to_evidence(client):
    page = client.get("/")
    assert page.status_code == 200
    assert 'id="individual-case-study"' in page.text
    assert 'id="group-case-study"' in page.text
    assert "http://159.223.105.162/" in page.text
    assert "https://github.com/mtm5913/lecture-to-learning" in page.text
    assert "Aug 2020" in page.text
