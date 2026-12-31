---
name: pages-deploy-branch-safety
description: Cloudflare Pages deploy safety — name preview vs production and the exact branch in the command before deploying.
---

# Pages Deploy Branch Safety

## Name the target before you deploy

- State whether the deploy is a preview or production before you run any command.

- Name the exact branch for the deploy and write it in the command you run.

- Never run a Pages deploy without an explicit branch flag.

- Check the deploy script first and add the branch flag there when the script omits it.

## Deploy with an explicit branch

- Run `wrangler pages deploy . --project-name <project> --branch <branch>` from the assembled directory.

- Use a staging branch name for a preview and use main only for a production deploy.

- Run one deploy at a time and wait for it to finish before you start the next one.

- Keep the production branch out of any preview command and keep preview branches out of any production command.

## Verify the live target after you deploy

- Read the deployment record after the deploy and confirm the branch and the target match what you intended.

- Open the live preview URL and confirm the change is present there before you report the deploy as done.

- Open the production URL and confirm it is unchanged after a preview deploy.

- Roll the production deploy back to the previous version at once when a preview lands on production and report the rollback to the user.

- Verify the Functions layer by reading the language specific open graph image after a deploy when the site relies on Functions.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep the preview branch name in the deploy script so a bare command can never run by accident.

- Check the live build hash on the preview URL before you tell the user the preview is ready.
