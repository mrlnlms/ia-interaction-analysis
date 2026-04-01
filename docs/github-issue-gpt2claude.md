# Issue: Projects in "More" dropdown not discovered — 148 vs 1,159 conversations

Hey, first off — thank you for building this. OpenAI's official export has been broken for weeks (I made 9 requests, got 1 corrupt file), and your tool was the only way I could actually get my data out.

I ran into an issue with project discovery though. My first scan only found **148 conversations across 5 projects** — the ones pinned in the sidebar. But I actually have **48 projects** hidden behind the "More" dropdown.

The problem is that both `/backend-api/projects` and `/backend-api/gizmos/discovery/mine` return 404 now, so the tool relies on DOM scanning. But projects inside the "More" dropdown don't get picked up — even with the dropdown open.

## The workaround that worked for me

I had to manually click into **every single project** in the "More" menu to force-load its conversations. After doing that and re-running with incremental export:

| | First run | After workaround |
|---|---|---|
| Conversations | 148 | **1,159** |
| Projects | 6 | **48** |
| Messages | ~3k | **19,173** |
| File size | 10 MB | **49.2 MB** |
| Date range | Mar 2024 | **Dec 2022** |

Almost 1,000 conversations were completely invisible on the first run. That's **87% of my data** that would have been lost.

![Export complete — 1159 conversations from 48 projects](chatgpt-export-1159-screenshot.png)

## Suggestion

Maybe worth adding a note in the README about this? Something like: "If you use ChatGPT Projects, click into each project before running the scan to ensure all conversations are discovered."

Or even better — the tool could detect the "More" dropdown and prompt users to expand it, or try to programmatically trigger the loading.

## Context

I'm a UX researcher running a longitudinal study on human-AI interaction across multiple platforms. Getting this data out was critical — and honestly, the friction of exporting from OpenAI vs every other platform I use is night and day. This tool literally saved my research.

Thank you again 🙏
