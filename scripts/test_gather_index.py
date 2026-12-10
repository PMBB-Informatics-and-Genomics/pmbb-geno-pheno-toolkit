import importlib.util
import re
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location("gi", Path(__file__).with_name("gather_index.py"))
gi = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gi)


def test_build_entry():
    e = gi.build_entry(
        {"name": "pmbb-nf-toolkit-phenotyping", "html_url": "https://github.com/O/pmbb-nf-toolkit-phenotyping"},
        {"display_name": "Phenotyping", "category": "phenotyping", "description": "d", "doi": "10.5281/zenodo.1",
         "platforms_tested": ["local-docker", "lpc"]},
        {"tag_name": "v1.0.0", "html_url": "u"},
        {"conclusion": "success"})
    assert e == {"repo": "pmbb-nf-toolkit-phenotyping", "url": "https://github.com/O/pmbb-nf-toolkit-phenotyping",
                 "display_name": "Phenotyping", "category": "phenotyping", "description": "d", "version": "v1.0.0",
                 "release_url": "u", "doi": "10.5281/zenodo.1", "ci": "success",
                 "platforms_tested": ["local-docker", "lpc"]}


def test_build_entry_no_release_no_runs():
    e = gi.build_entry({"name": "r", "html_url": "h"}, {"display_name": "R"}, None, None)
    assert e["version"] is None and e["ci"] is None and e["doi"] is None


def test_render_and_splice():
    entries = [
        {"display_name": "SAIGE", "url": "https://x/s", "category": "association", "description": "d2",
         "version": "v1.0.0", "release_url": "https://x/s/r", "doi": None, "ci": "success", "platforms_tested": []},
        {"display_name": "Phenotyping", "url": "https://x/p", "category": "phenotyping", "description": "d1",
         "version": None, "release_url": None, "doi": "10.5281/zenodo.1", "ci": "failure", "platforms_tested": ["lpc"]},
    ]
    table = gi.render_table(entries)
    lines = table.splitlines()
    assert lines[0].startswith("| Pipeline |")
    assert "[SAIGE](https://x/s)" in lines[2]            # association sorts before phenotyping
    assert "[v1.0.0](https://x/s/r)" in lines[2]
    assert "[10.5281/zenodo.1](https://doi.org/10.5281/zenodo.1)" in lines[3]
    readme = "intro\n<!-- pipeline-index:start -->\nold\n<!-- pipeline-index:end -->\nouttro\n"
    out = gi.splice(readme, table)
    assert out.startswith("intro\n<!-- pipeline-index:start -->\n| Pipeline |") and "old" not in out
    assert out.endswith("<!-- pipeline-index:end -->\nouttro\n")


def test_splice_requires_markers():
    with pytest.raises(ValueError):
        gi.splice("no markers here", "t")


def test_render_escapes_pipes_in_cells():
    entries = [{"display_name": "A", "url": "u", "category": "prs", "description": "x | y",
                "version": None, "release_url": None, "doi": None, "ci": None, "platforms_tested": []}]
    row = gi.render_table(entries).splitlines()[2]
    assert "x \\| y" in row and len(re.split(r"(?<!\\)\|", row)) == 9  # 7 cells


def test_is_listed_skips_sandbox_and_archived():
    assert gi.is_listed({"name": "pmbb-nf-toolkit-phenotyping", "archived": False})
    assert not gi.is_listed({"name": "pmbb-nf-toolkit-sandbox", "archived": False})
    assert not gi.is_listed({"name": "pmbb-nf-toolkit-old", "archived": True})
