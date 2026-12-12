# Install shipsafe

shipsafe has two skills, `secure-code` and `secure-design`. Each is a folder with a `SKILL.md`, in the [Agent Skills](https://agentskills.io/specification) format. Installing means putting those folders where your agent looks for skills.

## Get the files

Either clone the repository or download the archive from the releases page and unzip it. Every release publishes these files automatically (a pre-release for each push to `develop`, the official one when `develop` is merged into `main`):

| File | Contents |
| --- | --- |
| `shipsafe-<version>.zip` | Both skills, the Claude Code plugin manifests and the installer |
| `secure-code-<version>.zip`, `secure-design-<version>.zip` | One skill each, in a folder named after the skill |
| `SHA256SUMS` | Checksums; verify with `sha256sum -c SHA256SUMS` |

## One command

From the cloned repository or the unzipped `shipsafe` folder:

```bash
scripts/install.sh --agent claude        # also: codex, antigravity, copilot, cursor
scripts/install.sh --agent codex --project            # into the current project
scripts/install.sh --agent copilot --project ~/work/app --skill secure-design
scripts/install.sh --dir /path/to/skills              # any other agent
```

It copies the skills and replaces an older copy of the same skill. Start a new session afterwards. It needs a Unix shell; on Windows use WSL or copy the folders by hand.

## Where each agent reads skills

These paths come from each vendor's documentation, read on 2026-12-12. Only the Claude Code manifests were tested with a Claude Code command; for the other agents the installer was tested by checking that files land in these folders, and the skills by checking their format against each vendor's rules, not by running the agent.

| Agent | For you (`--agent X`) | For one project (`--project`) | Source |
| --- | --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` | <https://code.claude.com/docs/en/skills> |
| OpenAI Codex | `~/.agents/skills/` | `.agents/skills/` | <https://learn.chatgpt.com/docs/build-skills> |
| Google Antigravity | `~/.gemini/config/skills/` | `.agents/skills/` | <https://antigravity.google/docs/skills> |
| GitHub Copilot | `~/.agents/skills/` or `~/.copilot/skills/` | `.github/skills/` (also `.agents/skills/`, `.claude/skills/`) | <https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills> |
| Cursor (Grok Build) | `~/.cursor/skills/` (also reads `~/.agents/skills/`) | `.cursor/skills/` (also reads `.agents/skills/`, `.claude/skills/`) | <https://docs.grok.com/build/agents-window/skills> |

**Cursor.** Cursor's documentation redirected to another domain when it was checked, and no page confirmed a skills folder. Use `--dir` with the folder your Cursor version documents. If it reads `.claude/skills` or `.agents/skills`, the matching rows above work.

## Release candidates

Pushes to `develop` publish `X.Y.Z-rc.N` pre-releases. Download one from the releases page, mark it as pre-release in the list, and install it the same way. The manifests inside carry the rc version. Use official releases unless you are testing a change.

## Claude Code as a plugin

From a marketplace, once the repository is published:

```text
/plugin marketplace add jmurillov1/shipsafe
/plugin install shipsafe@jmurillov1
```

From the unzipped archive:

```bash
claude --plugin-dir /path/to/shipsafe
```

Plugin skills are named `shipsafe:secure-code` and `shipsafe:secure-design`.

Other agents have their own plugin commands (for example `agy plugin install <url or path>` for Antigravity, or `gh skill` for GitHub Copilot). They were not tested with this repository, so the skill folders above are the supported route.

## Check it worked

Ask: "Which security skills do you have?" or run your agent's skill listing. Then try "Threat model a login and file upload feature before we build it."

## Python

The applicability record script (`scripts/asvs_record.py` inside each skill) needs Python 3. Nothing else is required.

## Update or remove

Run the installer again after downloading a newer version. To remove, delete the `secure-code` and `secure-design` folders from the paths above.
