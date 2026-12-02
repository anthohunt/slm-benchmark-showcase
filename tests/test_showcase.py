import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_showcase as cs  # noqa: E402


def test_local_links_exist():
    assert cs.check_local_links() == []


def test_english_and_french_readmes_match():
    assert cs.check_readmes_match() == []


def test_images_are_valid_and_light():
    assert cs.check_images() == []


def test_no_private_data_in_tracked_files():
    assert cs.check_private_data() == []


def test_private_patterns_catch_known_leaks():
    samples = {
        "e-mail address": "contact: someone@example.org",
        "IPv4 address": "server at 10.0.12.7",
        "local path": "saved in /home/anthony/bench",
        "banned vendor name": "a " + "De" + "ll laptop",
        "school domain": "user@" + "mines-" + "albi.fr",
    }
    for label, text in samples.items():
        assert cs.PRIVATE_PATTERNS[label].search(text), label
    assert not cs.PRIVATE_PATTERNS["banned vendor name"].search("Modelling")
