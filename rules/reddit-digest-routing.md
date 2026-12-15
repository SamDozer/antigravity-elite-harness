---
trigger: model_decision
description: "Use when asked to survey, mass-read, or gauge sentiment across many Reddit threads or several subreddits"
---
- For wide Reddit surveys (many threads, several subreddits, last 30 days) use the reddit-digest skill. It talks only to Parallel, never to reddit.com.
- Single known thread: Parallel web_fetch with allow_live_fetch false.
- Never scrape reddit.com, never use a Reddit login or cookies (see web-research-routing.md).
