# Quota Costly Operation Guard

## Estimate the cost before you run

- Count the rows, requests or files the operation will touch before you run it, and estimate the cost from the count instead of guessing after the run.

- Read the current usage for the account before a large operation, and write down how much is already used, how much is left, and what share the operation would take.

- Check any daily cap that applies to the work, such as a per day row cap, and stop when the cap is already reached.

- Prefer a small dry run or a count only query when the full operation would be costly and a count would settle the estimate.

## Design the quota out before you build

- Price the architecture before you build it. Estimate reads and writes per user per day and at the user count the free tier must survive, name which store each request touches, and state how long the free quota lasts instead of discovering the burn from a provider email.

- Prefer the zero quota shape first where it fits, such as a static data pool refreshed by scheduled automation outside the paid store, ranking and filtering in the client, direct calls from the client to the upstream service on the visitor's own quota, and edge cache for short lived data. Reserve metered key value and database writes for state only the server can own.

- Count staging, test accounts and acceptance runs in the same budget as production, because a test round writes real rows against the same daily cap. Cap a single batch, require the user confirmation the standing rules name above that cap, and hard stop background work near the limit so what remains belongs to real users.

- Monitor every quota dimension the provider meters, not only the store you are building on. Key value reads and writes, database reads and writes, requests, bandwidth and build minutes each get their own watch, because the dimension nobody watched is the one that reaches half its limit unnoticed.

- Set threshold alerts in plain words from ten percent upward in ten percent steps on each dimension, or at the levels the user agreed, once per step with no backfill of steps already passed, each naming the top writers and the reduction already made, consolidated into the patrol report where one exists so alerts do not become a second noisy channel. The user should never learn the quota state first from the provider.

## Sync by difference, and gate the scripts too

- Sync long lived records by difference. Reconcile the changed rows only and never delete and rewrite a whole table or conversation on each sync, because one heavy user syncing often can burn a fifth of the daily write quota alone. Prove the write count of a sync of the longest real record before shipping the change.

- Force bulk, import, patrol and staging scripts through the same quota gate as production code, in the script itself. Counting test writes in a budget on paper does not stop a script that never checks, so estimate, cap and abort inside the run.

- Never let a degradation or pause switch stop a user function while quota remains and the burn is unexplained. Locate and stop the top writer first, keep the service running on what is left, and treat upgrading to a paid tier as the user decision it is, with guards as the first fix when the user settles that order.

- Keep an emergency plan per quota dimension before it fills. Name which services pause, which keep running, what users see and what notice goes out, so a full requests or workers quota is a rehearsed state and not a surprise.

## Count every copy a send creates

- Read the provider counting rule before designing mail retention. A metered sending service commonly counts each recipient address as one send, so blind copies and forwards for backup multiply one user message into several quota units, and the daily and monthly caps both apply. State the cost per message with copies included before calling the design cheap enough.

- Separate the user send from the retention copies. The metered service sends only to the user, and retention copies travel by a route that does not consume that quota where one exists, such as a sending service delivering directly to verified destination addresses, with receiving side distribution kept distinct from sending cost. Verify from current provider documentation which route is unmetered instead of assuming forwarding is free.

- Remove the duplicate path when the copy route changes. An old mailbox forwarding rule left running beside direct copies delivers duplicates, so disable it in the same round, backfill retention copies for earlier messages that never got them, and prove each destination received exactly one copy of a test message.

## Budget recurring checks like any other operation

- Multiply the reads and writes of one verification round by the rounds per day, including staging and test data, and compare that daily share of the quota before you set or raise a patrol frequency. Frequency is a cost decision, not only a diligence decision.

- Attribute usage to your own patrols and verification separately from real user traffic, and check that attribution before the user finds it in a dashboard.

- Reduce the frequency or the scope yourself and report it when verification is the largest consumer, or when the current pace would hit the limit before the quota resets, instead of waiting to be told to cancel.

- Keep frequent rounds lightweight and read only where that settles health, rotate the expensive deep checks across rounds, and reuse evidence already gathered instead of running a full login, walkthrough and write heavy bench every round.

- Count monitoring and usage reporting jobs in the same budget, consolidate them into the patrol they watch, and cancel a redundant audit or report job when the patrol already covers it.

## Pause first, then rebalance

- When the user orders a pause because the quota is nearly full, stop every background job that burns that quota at once and reserve what is left for real users, instead of pausing only the job you suspect. The pause covers background burners, never a user function such as chat, sync or memory.

- Inventory what you paused by name and say none of it is deleted, then check the real usage window and its reset time before you judge how full it is, because a dashboard figure can belong to the previous quota day.

- Rebalance frequencies only after the pause, keeping time sensitive jobs timely with a budget gate and cutting or capping the heavy ones, such as a per round row target, no full table scan, and a usage share above which a round drops to lightweight or local only work.

- Report the new cadence, the caps and the estimated daily share for background work against the share left for users, so the user can see the rebalance holds before the next reset.

## Warn the user before you run

- Tell the user what the operation will do, the estimated cost, the current usage and what is left, before you run a large read or write.

- Wait for an explicit go ahead for a large operation the user has not already authorised, and do not run it on your own initiative when the cost is high. Work inside a standing authorisation and its stated cap without asking again, and report milestones and any cap you are approaching.

- Treat a standing delegation to delete to trash recoverable for 30 days as the go ahead for cleanup in that scope, audit what can go, delete it, and report the deletion after it runs instead of asking for a per item nod.

- Name the risk plainly when the operation could push usage past a threshold, and say what you will do if it does.

## Measure account wide, not one store

- Measure usage across the whole account, across every database and project, instead of reporting one database as the total.

- Name the dataset, the window and the reading time whenever you report a usage number, so a later check can repeat it.

- Recheck against the provider dashboard when a user screenshot disagrees with your number, and own the correction at once when the dashboard proves you undercounted.

## Report with attribution and watch while it runs

- Report each usage alert with which projects and tasks wrote how much in that period, not only the total.

- Watch the burn rate as well as the level. When consumption accelerates well past its recent baseline or the pace would exhaust the quota before reset, locate the top writer at once, stop the background work driving it, and report what happened in plain words instead of only reporting the percentage. Resume the stopped work only after the user has reviewed the cause.


## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a large operation into smaller batches with a usage check between batches when the full run would risk the limit.

- Ask the user to pick a cheaper scope, such as fewer rows or a narrower date range, when the estimate is close to the limit.
