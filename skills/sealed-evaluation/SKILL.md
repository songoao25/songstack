---
name: sealed-evaluation
description: Sealed evaluation — freeze scoring rules, pass mark and test set before running; change nothing after the run starts.
---

# Sealed Evaluation

## Freeze the rules before you run

- Write the scoring rules, the pass mark, and the exact test set identifier before you run anything.

- Freeze the judging rules before you look at any result and change nothing after the run starts.

- Record where the truth values come from and confirm the source is independent of the tool you are testing.

- Treat a rule change after results as a new evaluation and rerun it from the start.

## Build a fresh sealed set

- Build the formal test set from material the tested side has never seen.

- Downgrade any set used during development to a regression set and never report its numbers as a formal score.

- Keep the sealed set closed until the run finishes and keep the answers apart from the questions during the run.

- Check that no question in the sealed set overlaps a development question or an example you already used.

## Run once and report with provenance

- Run the sealed set once and run each candidate in its own serial process with no shared load.

- Report the score together with the set source, the truth source, the frozen rules, and the limits of the run.

- Name a development set result as a regression reading and never as a formal result.

- Explain a miss from the evidence in the run instead of inventing a cause for it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use a development set for quick regression checks between formal runs and keep those numbers out of formal reports.

- Ask the user for a fresh sealed set when the current one has leaked into development work.
