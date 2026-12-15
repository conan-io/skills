# Conan skills

Agent skills for [Conan](https://conan.io), the C and C++ package manager. A skill is a folder with a `SKILL.md` file that coding agents, such as Claude Code, Codex, GitHub Copilot, Cursor or Gemini CLI, load when a task needs it.

| Skill | Covers |
|---|---|
| [conan](skills/conan/SKILL.md) | Conan 2 with CMake and other build systems: adding libraries to a project, profiles, options, lockfiles, prebuilt binaries, common errors, Conan 1 migration, creating packages and cross-building |

The `conan` skill works with Conan 2.5 or later. Instructions that need a newer version say which one.

## Install

Copy the `skills/conan` folder into the skills folder of your agent. Claude Code reads `.claude/skills`, and most other agents read `.agents/skills`. Use the folders in a project to share the skill with everyone who works on it, or the ones in your home folder (`~/.claude/skills` and `~/.agents/skills`) to use it in all your projects.

```sh
tmp=$(mktemp -d)
git clone --depth 1 https://github.com/conan-io/skills.git "$tmp"
mkdir -p .agents/skills .claude/skills
cp -R "$tmp/skills/conan" .agents/skills/
cp -R "$tmp/skills/conan" .claude/skills/
rm -rf "$tmp"
```

To update the skill, delete the copied folders and run the commands again.

You can also install it with one of these tools:

```sh
npx skills add conan-io/skills
gh skill install conan-io/skills conan   # GitHub CLI 2.90 or later
```

## Tests

`test/test_skill.py` checks that the installed Conan parses every `conan` command in the skill, and that `SKILL.md` links every reference file:

```sh
pip install conan pytest
pytest test
```

The CI runs the tests with Conan 2.5, the latest release and the `develop2` branch, and every night with `develop2`.

## License

[MIT](LICENSE.md)
