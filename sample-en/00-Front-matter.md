# Stop Supervising Your Agents

Let your AI coding team do the work, verify it, and merge it

talentneo

English edition · Version 1.0.0 · 2026-12-28

---

## Copyright

**Stop Supervising Your Agents**

**Version:** 1.0.0

**Release date:** 2026-12-28

**Author:** talentneo

**Identifier:** `urn:uuid:d46f71e6-8e38-4635-a0a0-d7026cde54d7`

### Copyright and License

All Rights Reserved © 2026 talentneo. No part of this book may be reproduced, distributed, adapted, or sold in any form without the author's written permission, except for quotations within reasonable limits that credit the source (title, version, author).

The templates and checklists in Appendix A are an exception: they are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and you are free to use and modify them in your own projects, teams, and products as long as you give credit.

### About How This Book Was Written

This book was written with AI assistance; the content was reviewed and approved by the author.

---

## Preface

In the first few weeks of writing code with an agent, many people have had the same illusion: the time spent writing code has been saved. A few weeks later, another feeling catches up: the time that was saved is now going into review. You paste a screenshot and an error message into the chat, wait for it to say "found it," then run it yourself—and it isn't found. So you start to wonder: am I using the agent, or is the agent using me?

The first Chinese edition started from that doubt. It offered a "trust curve": between watching one or two agents at once and letting them auto-merge PRs with confidence lie several stages, and each one has to be built up brick by brick. That curve is the backbone of this book, and the second edition, which you are now reading in English, keeps it as is. But a curve describes the result and says little about the process: why teach an agent to verify first rather than to write code first; why the thicker the rules file gets, the dumber the agent gets; where a correction has to be written down to be settled once and for all; how to let an agent work while you sleep with peace of mind, so that in the morning you audit decisions, not replay the night. The second edition fills in that process.

So the second edition has four more pieces than the first. One is intent alignment: when an agent gets something wrong, it is often because what it read was wrong to begin with—Chapter 3 covers restating the goal, delusional goals, and vocabulary, the "before you open your mouth" step that the first edition did not cover. The second is principles: Chapter 2 adds the breakfast factory model—the limiting step, managerial leverage, catching defects at the cheapest stage—so that "why verification comes first and merging comes last" is no longer just a rule of thumb. The third is slimming the prose and upgrading corrections (Chapter 9): a doc audit you can run in one pass, and an order for turning a correction into architecture, types, and lint. The fourth is overnight delivery: the overnight contract, the decision log, and a few good bots in Chapter 13. On top of that, each of the first edition's ten chapters gained one to three new sections, and the book grew from ten chapters to fourteen.

The three parts correspond to the three levels at which trust grows, and they are meant to be read in order. Part I, "The Personal Loop" (Chapters 1–6), is about how one person goes from supervising to overseeing: first recognize the dilemma, get the trust curve and two principle models, learn to say it clearly, then give the agent the ability to verify and to navigate, and finally learn to understand what it is doing. Part II, "Storing Trust" (Chapters 7–12), is about making trust not depend on luck: skills and principles, evals, slimming the prose and upgrading corrections, the pipeline from triage to fix, who the codebase is for, and agent-friendly architecture. Part III, "Overnight Delivery" (Chapters 13–14), assembles all the parts into contracts, a bot team, and a 30-day roadmap. This order is the order in which trust grows, and it is the one least likely to let you skip a step. If your time is limited, Chapter 4 and Chapter 9 each end with a small task you can start on today; you can begin there.

The example that runs through the book is a fictional desktop note-taking app, Inkwell (Electron, React, TypeScript). Its control skill, feature map, eval task cards, CI rules, and overnight contract are all given in a shape you can apply directly, and Appendix A collects them into templates. You do not have to be writing a note-taking app yourself; just follow the shape and swap in your own. The numbers in Inkwell are illustrative, not industry benchmarks; descriptions of tools are current as of December 2026, and the practices themselves do not depend on any particular version.

What it is not. It is not a tool manual: the book mentions Chrome DevTools Protocol, Puppeteer, and ESLint, but only in terms of what they can do, never the parameters of a particular version; tools change every six months, and "having the agent verify its own work" does not. It is not a tutorial on running many agents at once: the ceiling on parallelism is not model capability but your trust in the agent; run more before the trust is there, and all you do is copy the same mistake more times. It is also not a set of recipes that work if you copy them verbatim: every practice comes with its reasoning, but every codebase fails in its own way, and a better approach is to read the templates until you understand them, run them once on your own project, and then adapt them to make them yours.

The best way to read this book is to work along on the project you know best as you read. The task at the end of Chapter 4 is small: have the agent launch the app once and take a screenshot. Starting from that one screenshot, you will gradually find that you are no longer the supervisor.

For the sources of this book's methodology and further reading, see the References at the end of the book.

## Contents

- Part I. The Personal Loop: From Supervising to Overseeing
  - Chapter 1. The Supervisor's Dilemma: Why Agents Made You Busier
  - Chapter 2. The Trust Curve: Four Stages of Autonomy
  - Chapter 3. Say It Clearly: Restating the Goal, Delusional Goals, and Vocabulary
  - Chapter 4. Verification: The Most Important Skill
  - Chapter 5. The Feature Map: Giving the Agent a Map of Your Product
  - Chapter 6. Supervising an Agent That's Faster Than You: Planning with Code
- Part II. Storing Trust: Skills, Codebase, and Pipeline
  - Chapter 7. Skills: Writing Experience Down in Markdown
  - Chapter 8. Evals: Unit Tests for Skills
  - Chapter 9. Slimming the Prose and Upgrading Corrections
  - Chapter 10. From Local to Cloud: The Triage–Reproduce–Fix Pipeline
  - Chapter 11. Greenfield and Brownfield: Who Is the Codebase For?
  - Chapter 12. Agent-Friendly Architecture and Layered Enforcement
- Part III. Overnight Delivery: Contracts, a Bot Team, and Landing It
  - Chapter 13. Overnight Runs and a Bot Team
  - Chapter 14. Landing It: A 30-Day Roadmap and the ROI
- Afterword
- Appendix A. Templates and Checklists
- References

---
