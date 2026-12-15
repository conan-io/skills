import argparse
import os
import re
import shlex

import pytest

from conan.api.conan_api import ConanAPI
from conan.cli.cli import Cli
from conan.cli.command import ConanArgumentParser

_SKILL_FOLDER = os.path.join(os.path.dirname(__file__), "..", "skills", "conan")
# Commands that no command parser sees: the Conan 1 commands that the skill shows on purpose, to
# translate them, and "conan --version", which the Cli answers itself
_UNPARSED_COMMANDS = {"conan profile new default --detect", "conan create . user/channel",
                      "conan user <user> -r <remote> -p <password>",
                      "conan upload <ref> --all -r <remote>", "conan --version"}


def _load(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _skill_commands():
    commands = set()
    for root, _, files in os.walk(_SKILL_FOLDER):
        for f in files:
            text = _load(os.path.join(root, f))
            commands.update(re.findall(r"^(conan .+)$", text, re.MULTILINE))
            commands.update(re.findall(r"`(conan [^`]+)`", text))
    return sorted(commands - _UNPARSED_COMMANDS)


@pytest.mark.parametrize("command", _skill_commands())
def test_skill_commands_parse(command, monkeypatch, tmp_path):
    # Running the commands would need network and real projects, so they are only parsed
    class Parsed(Exception):
        pass

    def parse_only(parser, args=None, namespace=None):
        argparse.ArgumentParser.parse_args(parser, args, namespace)  # exits on a wrong argument
        raise Parsed()

    monkeypatch.setattr(ConanArgumentParser, "parse_args", parse_only)
    with pytest.raises(Parsed):
        Cli(ConanAPI(str(tmp_path))).run(shlex.split(command)[1:])


def test_skill_links_references():
    links = re.findall(r"\]\((references/[^)]+)\)", _load(os.path.join(_SKILL_FOLDER, "SKILL.md")))
    files = [f"references/{f}" for f in os.listdir(os.path.join(_SKILL_FOLDER, "references"))
             if f.endswith(".md")]
    assert sorted(links) == sorted(files)
