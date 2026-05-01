import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_required_files_exist():
    assert (ROOT / "index.html").exists(), "index.html should exist"
    assert (ROOT / "styles.css").exists(), "styles.css should exist"
    assert (ROOT / "script.js").exists(), "script.js should exist"


def test_index_contains_vercel_style_landing_page_structure():
    html = (ROOT / "index.html").read_text()
    assert "<!DOCTYPE html>" in html
    assert "Static Page Template" in html
    assert "Deploy-ready static site" in html
    assert "styles.css" in html
    assert "script.js" in html
    assert "Develop" in html and "Preview" in html and "Ship" in html


def test_css_contains_expected_design_tokens():
    css = (ROOT / "styles.css").read_text()
    assert "--text: #171717" in css
    assert "--blue: #0a72ef" in css
    assert "--pink: #de1d8d" in css
    assert "--red: #ff5b4f" in css
    assert "box-shadow" in css
    assert "Geist" in css


def test_script_updates_deploy_stamp():
    js = (ROOT / "script.js").read_text()
    assert "deploy-stamp" in js
    assert "toLocaleString" in js
