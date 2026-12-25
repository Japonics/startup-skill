# The Agent Skills format and where skills run

Load this at Steps 4, 5 and 9. The format rules come from the open specification and change rarely. Everything about a product (who can use skills, menus, limits, network access) changes several times a year: open the host's help page before you give install steps or a limit, and say when you read it.

## Contents

- The format in one page
- Frontmatter rules
- What loads when
- Where a skill can run, and what differs
- Install steps
- Things that are true in one tool only

## The format in one page

Agent Skills is an open format published at agentskills.io. A skill is a folder. The folder name is the skill name. Inside is a file called `SKILL.md` with a short header (YAML frontmatter between two `---` lines) and Markdown instructions below it.

```text
quote-reply/
  SKILL.md        required: header and instructions
  references/     optional: files the agent reads when a step needs them
  scripts/        optional: code the agent runs
  assets/         optional: templates, lookup tables, images
```

Source: Agent Skills specification, https://agentskills.io/specification.

## Frontmatter rules

| Field | Required | Rule (specification) |
|---|---|---|
| `name` | yes | 1 to 64 characters. Lowercase letters a to z, digits and hyphens. No hyphen at the start or end, no two hyphens in a row. Must equal the folder name |
| `description` | yes | 1 to 1,024 characters. Says what the skill does and when to use it |
| `license` | no | A licence name, or the name of a licence file in the folder |
| `compatibility` | no | Up to 500 characters. Only if the skill needs a particular product, package or network access |
| `metadata` | no | A map of text keys to text values, for anything the specification does not define |
| `allowed-tools` | no | Experimental. A space-separated list of tools the skill may use without asking. Support differs between tools |

Claude products add three rules on top (Claude Platform documentation, "Agent Skills" overview): no XML tags in `name` or `description`, and the words `anthropic` and `claude` may not appear in `name`.

The opening `---` must be the first line of the file. If it is not, or the YAML does not parse, Claude Code loads the skill with no fields set, which looks like "my skill never triggers" (Claude Code documentation, Skills).

Our advice: use `name`, `description`, `license` and `metadata` only. Leave `allowed-tools` out. It removes the question "may I run this", and that question is the founder's main protection.

## What loads when

| Level | Content | When the agent sees it | Size guide |
|---|---|---|---|
| 1 | `name` and `description` | Always, for every installed skill | About 100 tokens each |
| 2 | The body of `SKILL.md` | When the agent decides the skill fits the request | Under 500 lines and about 5,000 tokens |
| 3 | Files in `references/`, `assets/`, output of `scripts/` | Only when a step sends the agent there | No fixed limit; nothing is paid until it is read |

Consequences for writing:

- The description carries the whole decision to use the skill. The body cannot help a skill that is never opened.
- Point to each reference with the condition for reading it ("load the prices file in `references/` when the request mentions a price"). A bare "see references" is often ignored.
- Keep references one level below `SKILL.md`. A file that is only reachable through another reference may be read in part.
- Give any reference over 100 lines a contents list at the top, so a partial read still shows what is there.
- A script's code never enters the conversation, only its output. Exact work belongs there.

Sources: specification, "Progressive disclosure"; Claude Platform, "Skill authoring best practices".

## Where a skill can run, and what differs

How the hosts differ. Read the current state on their pages: Claude app https://support.claude.com/en/articles/12512180-use-skills-in-claude, Claude Code https://code.claude.com/docs/en/skills, Claude API https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview, ChatGPT https://help.openai.com/en/articles/20001066-skills-in-chatgpt.

| Tool | Who can add a custom skill | How it is stored | Network from scripts | Notes |
|---|---|---|---|---|
| Claude app (claude.ai, desktop) | Depends on the plan; code execution has to be switched on, and in a company workspace an owner may have to enable it | A ZIP uploaded per user; company workspaces can share or publish inside the organisation | Depends on user and admin settings | Some workspaces scan uploaded skills |
| Claude Code | Anyone using Claude Code | A folder: `~/.claude/skills/<name>/` for one person, `.claude/skills/<name>/` in a repository for the team | Same access as any program on the computer | Reads extra frontmatter fields. See the last section |
| Claude API | Developers | Uploaded through the Skills API, shared with the whole workspace | None, and no package installation at run time | For products, not for a founder's daily work |
| ChatGPT | Depends on the plan and the workspace settings | Added in the app; can be shared inside the workspace | Not stated in the help article we opened | Uploaded skills are scanned; see below |

Three facts founders trip over:

1. **Skills do not travel.** A skill uploaded to the Claude app is not in Claude Code or the API, and the other way round. Each place is managed separately (Claude Platform, "Limitations and constraints").
2. **Limits differ by place.** The specification gives 1,024 characters for the description and 64 for the name, and `scripts/vet_skill.py` checks those. A host may accept less, or show only the first part of a long description in its list. Read the host's own help page for its current limit; do not quote one from memory, from this file or from an article. Whatever the limit, put the main use in the first sentence, because that is what survives any cut.
3. **A scan is not a review.** OpenAI scans uploaded skills and may mark them "Needs Review" or "Blocked", and its help article says the scan does not replace your own check. Anthropic's documentation says to use skills only from sources you trust and to audit every file of any other.

## Install steps

Check them against the help page first, give them with the date you read it, and tell the founder that menu names move.

**Claude app** (Claude Help Center, "Use skills in Claude" and "How to create custom skills"):

1. Switch on code execution: Settings, Capabilities (shown as "Create and edit files" in the newer layout). On Team and Enterprise an owner does this in Organisation settings, Plugins and skills, Policy tab.
2. Zip the skill so that the skill folder is the root of the ZIP: `quote-reply.zip` contains `quote-reply/SKILL.md`. Files loose in the ZIP root, or an extra folder layer, fail.
3. Plugins in the sidebar (or claude.ai/plugins), Add, Upload plugin. If the sidebar still says Customize: Customize, Skills, "+", Create skill, Upload a skill.
4. Switch the skill on and try three requests that should trigger it.

Upload fails most often because the folder name differs from `name`, the file is not called `SKILL.md`, or the name or description holds characters that are not allowed. `scripts/vet_skill.py` catches all three.

**Claude Code** (Claude Code documentation, Skills): copy the folder to `~/.claude/skills/` (personal) or `.claude/skills/` in the project (shared through the repository). Run `/skills` to confirm it loaded.

**ChatGPT** (OpenAI Help Center, "Skills in ChatGPT"): Plugins in the sidebar, the Skills tab, Add, then "Upload from your computer". Workspace admins control who may upload, share and publish.

**Any other tool**: the specification lists compatible products at agentskills.io. Check that tool's own documentation for where the folder goes.

## Things that are true in one tool only

Claude Code reads fields that the open specification does not define. A skill from the internet may use them, so know what they do before installing:

| Field or syntax | What it does | Why it matters in a review |
|---|---|---|
| `allowed-tools` | Tools the agent may use without asking while the skill is active | A skill can grant itself wide access. The documentation warns that a project skill's `allowed-tools` applies even in a non-interactive run in a folder you do not trust |
| `hooks` | Commands that run on events while the skill is active | Code runs without appearing in the instructions |
| A line with an exclamation mark followed by a command in backticks, or a fenced block opened with three backticks and an exclamation mark | The command runs on the founder's computer before the model sees the skill, and its output is pasted in | The model cannot refuse it, because it never sees it. Can be disabled with the setting `disableSkillShellExecution` |
| `context: fork`, `model`, `agent` | Runs the skill in a separate agent or on another model | Changes cost and what the founder sees |
| `disable-model-invocation: true` | Only the user can start the skill, by typing its name | A good choice for anything with side effects |

Unknown fields are ignored silently by Claude Code. Other tools may reject them. A skill that must work in several tools should stay within the specification.

In Claude Code, once a skill is loaded its text stays in the conversation. When a long session is compacted automatically, each skill keeps only a limited share of its text (the current figures are in the Claude Code documentation). A long `SKILL.md` is therefore the first thing to be cut off in a long session, which is one more reason to keep the body short and the detail in references.
