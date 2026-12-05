import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent.parent

def run(*args, cwd=None):
    r = subprocess.run([sys.executable, str(ROOT / "main.py"), *args],
                       cwd=cwd or ROOT, capture_output=True, text=True, timeout=900)
    return r

def test_checks_mode():
    r = run("checks")
    assert r.returncode == 0, r.stdout + r.stderr
    m = re.search(r"CHECKS (\d+)/(\d+)", r.stdout)
    assert m and m.group(1) == m.group(2)

def test_about_exactly_350():
    text = (ROOT / "ABOUT.txt").read_text()
    assert len(text) == 350

def test_readme_full_spec():
    text = (ROOT / "README.md").read_text()
    for s in ["What is this about?", "What this does?", "How does this works?",
              "Requirements?", "Who is this for?", "Who is this against?",
              "Where to install this?", "How to install this?"]:
        assert s in text, s
    assert text.count("```mermaid") >= 5
    assert "```text" in text and "\u251c" in text
    assert "img.shields.io/badge" in text
    assert "assets/cover.png" in text

def test_cover_exists_and_sized():
    from PIL import Image
    with Image.open(ROOT / "assets" / "cover.png") as im:
        assert im.size == (2736, 912)

def test_wave_mode():
    r = run("wave", "52")
    assert r.returncode == 0
    assert "187 collision-checked names" in r.stdout

def test_plan_mode():
    r = run("plan")
    assert "9724" in r.stdout

def test_wave_deterministic_and_clean():
    import main
    w1, w2 = main.gen_wave(52), main.gen_wave(52)
    assert w1 == w2 and len(w1) == 187
    bank = {x.lower() for x in main.load_bank()}
    assert not ({x.lower() for x in w1} & bank)
