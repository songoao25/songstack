# Verify Before You Claim

## Check absence in the authoritative source

- Search the official documentation before you say a tool, API, CLI, or connector does not exist.

- Open the app bundle or the installed tool list when the claim is about a local capability, and name what you found there.

- Check the provider help pages and the installed skills before you conclude that no supported route exists.

- State only what the check proved, and name the source you checked when you report the result.

## Confirm the destination before you claim delivery

- Open the destination first and confirm it still exists before you say you sent something there.

- Read the destination after you send and confirm the item is present before you report delivery.

- Say the destination is gone when you cannot open it, and ask the user where to send the item instead.

## Confirm a deletion from the surface the user sees

- List every store the user facing view aggregates before you delete, and delete from each one.

- Flag a conflict between a standing cleanup rule and the user deletion order before you act, and follow the explicit order once the conflict is named.

- Reopen the user facing view after a refresh and read it again before you report the deletion as complete.

- Treat an item that is still visible as still present, and never explain it away as cache without a fresh read that proves it is gone.

- Report only the items the fresh read proves are gone, and name any store you could not check.

## Confirm ownership before you audit or fix a site

- Check who owns a site before you audit it or change it, and treat a forwarded link as a reference until ownership is confirmed.

- Ask the user when the ownership record is unclear instead of auditing the site as if it were theirs.

- Withdraw a finding promptly when the user says the site is not theirs, and name what you are withdrawing.

## Confirm on-device work is actually running

- Screenshot or otherwise read the device screen and confirm the target app is in the foreground on the expected screen before you say the work has started, because a dispatched tap or a launched process proves nothing about what is on screen.

- Prove progress with a visible count or state change after the first few actions, such as items remaining dropping, before you report a repetitive on-device task as under way.

- When a gesture produces no visible change, change the gesture itself, such as a longer vertical pull for pull-to-refresh, and re-check the screen, instead of repeating the same short gesture and reporting effort as progress.

- Say plainly when the connection to the device drops or the app is not open, name what remains undone, and resume from the verified count when access returns instead of going quiet or claiming the task is running.

## Evaluate a delivery date before you quote it

- Evaluate before offering any date, range or choice of dates. Define what delivery means for that promise, such as a first client live with entitlements claimable rather than every platform finished, and name that definition beside the date.

- List the blockers and unknowns the date depends on, such as an account not yet bought, a client whose real progress is unverified, a shell build, an unaccepted basic experience, a claim system not yet live and fixed commitments in the window. A date offered without that list is a guess dressed as a plan.

- State what makes the fast end possible and what breaks it, such as a frozen feature scope and one review rejection round, and what the slow end absorbs. When the user sets the bounds, evaluate inside them and say plainly whether they hold and under what conditions, instead of repeating the bounds back or replacing them with safer ones.

- Never present distant safe dates as options to avoid the evaluation. The user asking for a date is asking for the assessment, and an unassessed option set makes them do the work the claim was supposed to do.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Report unknown when the authoritative source cannot be checked instead of stating the claim anyway.

- Ask the user for the missing fact when a check needs access only the user has.
