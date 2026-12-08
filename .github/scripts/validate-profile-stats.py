import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


SVG_NAMESPACE = "http://www.w3.org/2000/svg"


def read_card(path):
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as error:
        raise SystemExit(f"{path}: {error}") from error

    if root.tag != f"{{{SVG_NAMESPACE}}}svg":
        raise SystemExit(f"{path}: expected an SVG document")

    return " ".join(" ".join(root.itertext()).split())


directory = Path(sys.argv[1])
stats_text = read_card(directory / "stats.svg")
if "GitHub Stats" not in stats_text or not re.search(r"Total Commits\s*:\s*\d", stats_text):
    raise SystemExit("stats.svg: expected a stats card with a commit count")

languages_text = read_card(directory / "top-langs.svg")
if "Most Used Languages" not in languages_text or not re.search(r"\d+(?:\.\d+)?%", languages_text):
    raise SystemExit("top-langs.svg: expected a languages card with percentages")
