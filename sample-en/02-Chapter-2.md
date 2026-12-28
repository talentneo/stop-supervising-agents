# Chapter 2. The Trust Curve: Four Stages of Autonomy

## Autonomy Is a Measure of Trust

We often say an agent is "very autonomous," as if autonomy were one of its parameters, printed on the product page alongside context length and reasoning speed. The reverse is closer to the truth: **autonomy is not a property of the agent but a measure of your trust in it.**

The same model with the same set of tools can auto-merge PRs in one person's hands, while in another person's hands even changing the color of a button has to be read line by line before it can be merged. The agent hasn't changed; what changed is what surrounds it: whether it can verify on its own, whether the codebase keeps bad patterns out, whether the author of a skill wrote the criteria for judgment clearly. The more of these things pile up, the more you dare to let go of. The person in Chapter 1 who pasted a screenshot 7 times on a Friday night and the person who later dares to let an agent auto-merge PRs can be the same person. The agent is still that agent; what changed is where that person sits on the curve.

So the question this book cares about needs to be swapped for a different one: between "watching one" and "auto-merge," what lies in between?

### The Trust Curve

Think of the curve this way: it's not science, it's an illustrative diagram. The horizontal axis is time; the vertical axis is how much you let go. The starting point is in the bottom-left corner: you're deeply in the loop, watching one or two agents at once, and every output has to pass your eyes. The end point is in the top-right corner: the agent merges PRs for you. In Inkwell's case, imagine you wake up in the morning and several PRs with evidence attached are already on main; all you have to do is spot-check.

Most people start by watching one or two agents closely: two chat windows open at once, every output personally reviewed, and not much actually landing by the end of the day. As verification, constraints, and skills are added one by one, the range you can let go of grows little by little, and the amount of code that can be merged rises with it. Plot how much you let go against how much gets merged, and the two are roughly inverse: as the degree of being in the loop goes down, the merge volume goes up. This is not "watch less, produce more," and the reason is in the shape of the curve.

Look at the shape first. Why is this curve gradual? Because every notch the degree of being in the loop drops, something has to be standing in that position for you. You stop reading its code line by line because verification is reading it for you. You stop running the app yourself to reproduce a bug because an agent running in the cloud is running it for you. As for the review inside the PR, the codebase's hard constraints have already kept bad patterns out before the merge. **Letting go is not courage; it is someone being on duty.**

### The Curve Measures You, Not the Model

This diagram is easy to misread as a "history of model progress," as if every model upgrade automatically lifted the curve another notch. Quite the opposite: it describes the change in one person's level of trust in the agent, and there is no shortcut from start to finish. Over the same period, the model is the same for everyone; some people stay at the point of watching one or two agents, others make it to auto-merge, and the difference is what got built in along the way.

A word about the horizontal axis too. The horizontal axis is time, but time by itself doesn't move you. Time spent is only a clock; what actually does the work are the skills written one by one and verified one by one during that time, and the constraints added one by one to the codebase. Take those away, and however long you wait, you'll still be standing where you were. Put the other way, this means the curve is something you can influence: every brick you lay lifts it a little, and how each brick is laid is what the following chapters are about.

## The Four Stages

Cut the curve into four segments and you get four stages. These four names—watching closely, local verification, cloud async, auto-merge—are this book's own. What lets you move up from each stage is a set of checks: you've done it by hand once, or watched the agent do it once, so you know what a good result looks like; you give the agent the same tools and signals you use yourself; you make each station prove its work and stop the line when it falls short; you read a few transcripts and turn recurring failures into tools, skills, or evals—once these are done, the loop has earned trust and can be allowed to run autonomously. This set of checks has a stern tone: until all of them are met, the loop runs under your nose. This book folds them into the criteria column of the table below. Every chapter that follows lands on one of these stages, so keep these four names in mind.

![Figure 1. The four stages of the trust curve: the arrows are labeled with the criteria for moving up to the next stage](figures/fig-01.svg)


| Stage | What you're doing | Criteria for moving up to the next stage | Cost of skipping it |
|------|-----------|----------------|-------------|
| One: watching closely | Deeply in the loop, watching every output; screenshots, pasting errors | You've done it by hand once and know what a good result looks like; the agent has the tools and signals you use, can run the app itself, and produces evidence you can re-check | It's the starting point, so there's nothing to skip; the real trap is trying to get out by "watching more," which only digs you in deeper |
| Two: local verification | Watching locally how it interacts with the app; adding skills | Every station proves its work and can stop the line when it falls short; you've read a few transcripts and turned repeated failures into tools, skills, or evals; you dare to close the terminal and let it run a task unattended to completion | Failures are invisible: the cloud report says "not reproduced," and you don't know which step it got stuck on |
| Three: cloud async | Cloud agents start work when a signal arrives; you only receive reports | The loop has earned trust: first pass through a "verify-only" tier, every PR comes back with evidence and a verdict, with almost no rework | If a skill has a flaw, the whole team inherits the flawed version |
| Four: auto-merge | The agent merges PRs; you spot-check on main | The end point | — |

### Stage One: Watching Closely

This is where Chapter 1 ended: you're the verifier and the bottleneck. You watch every output; when the agent says "done," you go run it, and when it fails you take a screenshot and paste the error. Many people stay in this stage a long time, because the way out is a little counterintuitive: trying to get out by looking more times or splitting things more finely goes in exactly the wrong direction. What actually gets a person out of this stage is the agent growing verification capability of its own: it can launch the app, navigate to the feature that's broken, capture a trace, and hand you the evidence. Chapter 4 is about how to make that happen, and we'll write the first control skill for Inkwell.

### Stage Two: Local Verification

At this stage the agent can run things itself, but you're still standing guard locally. Local is the best place to start, for one reason: locally, you can see how it launches the app, how it finds the entry point, and where it gets stuck. What you see there becomes the feature map and the skills, which Chapters 5 and 7 expand on. The criterion for moving to the next stage is plain too: you dare to close the terminal and go to a meeting, and when you come back it has finished the task and finished it correctly.

### Stage Three: Cloud Async

Move what works locally to the cloud and it becomes team infrastructure: built once, benefiting the whole team. Agents at this stage are woken by signals—for example, a bug report comes in, it reproduces it on its own, and hands back a report of "reproduced" or "fixed on main." The leverage is here too: local verification only makes you alone stronger, while agents running in the cloud benefit the whole team, and with the same control skill, nobody has to build it from scratch again. Chapter 10 covers this kind of triage agent and the environment it needs. The criterion for moving to the next stage is that the reports it hands back need almost no rework from you.

### Stage Four: Auto-Merge

The fourth stage sounds the scariest: the agent merges PRs for you. Picture such a morning: you wake up, and several PRs are already on main in the Inkwell repo—for example, the batch of bug reports the triage agent took on last night, each with evidence and a verdict attached. What you do is review on main, that is, spot-check after the merge. Gatekeeping before the merge is handed over to verification, hard constraints, and a few gates—covered in detail later. This works only because of what the earlier stages built up. Without verification, auto-merge amounts to sending unrun code straight into main; without hard constraints, the problems you spot-check on main will be too many to get through. Chapter 10 covers the day-to-day practice of reviewing on main. This is the same thing as the question at the end of Chapter 1: merging without looking at the process, only at the result, is daily routine in the fourth stage.

## The Breakfast Factory: Why Verification Comes First

Why the four stages are ordered this way—verification first, merging last—is clearest through the breakfast factory model. Imagine a breakfast factory that supplies several restaurants: at the morning rush, customers come in waves, everyone orders the same thing—eggs, toast, coffee—all three to be served together, hot, at consistent quality. The eggs take the longest to cook; while the eggs are cooking, the toast burns and the coffee goes cold. Now you're the manager of this factory, and you have to answer two questions: where do you start? Where do you check quality? The first question leads to the limiting step and throughput, the second to quality control, and turning the answers to both into the team's daily routine is managerial leverage. Carried over to agents, the best way to manage one also starts with a three-minute egg.

The **limiting step** is cooking the eggs. The eggs take three minutes, and every plate has to be scheduled around them; no matter how fast you toast the bread or brew the coffee, breakfast won't arrive one second earlier. Throughput is its other side: how many breakfasts you can serve per unit of time. If the limiting step doesn't move, adding people and pots alone won't raise throughput. In code, reproduction and verification are the slowest step, because for a long time they've depended on a human watching: someone opens the app, navigates to where the problem is, and looks at the result with their own eyes. Hand that capability to the agent and the time for the whole loop shrinks noticeably, and the scarcest resource—you—is freed up to set up several loops at once.

This explains the criterion from stage one to stage two. Why does "the agent can verify on its own" come first? Because it is the egg. However well you write prompts and however strong a model you switch to, what you're doing is toasting the bread a little faster. This is easy to verify in practice: the moment a control skill is in hand, you open several agents at once, and the fixes are all usable but the code quality is all over the place—parallelism has just given you more things to review and to throw away. So the order is firm: first teach the agent to verify that its own work is correct and good enough, then talk about loops.

**Managerial leverage** is about something else. A manager's output is the team's output; to get more out of the team you can add people or have people work longer, or you can train people in new skills and give them better tools. The latter kind is called managerial leverage: invest once, and the whole team's output rises. Carried over to agents, it's a human doing one thing once—writing a reusable skill, building a tool—and the output of the whole agent team rises with it. A team of agents equipped with good tools and good skills and a way to verify its own work can take on projects that one person could never fit into the schedule. This is also why the curve is "built": every brick is one act of leverage.

The breakfast factory has one more question: where to check quality. The answer is **catch defects at the cheapest stage**—a problem is cheapest to find when the thing hasn't traveled far and hasn't had other changes piled on top of it, and it gets more expensive the further it goes.

Take a hypothetical scenario in Inkwell. You want the agent to migrate the class names in the editor from a global stylesheet to CSS Modules. The one-shot migration PR is huge, and even if the before-and-after screenshots all match one by one, things still slip through in real use: a consumer of a global class name hidden in `src/features/settings/`, two `!important` declarations fighting over precedence. Every problem you find is expensive, because the PR is so large that changing one spot means rerunning the entire comparison.

A better approach is to turn the migration into one leaf component at a time, searching the whole repo for dependencies on a class name before deleting it; pairing before-and-after screenshots of each component across various themes and interaction states and handing them to another agent to review; and ending the round the moment a build or comparison check fails. That way every PR is small but carries many screenshots, and a problem gets fixed right where it showed up, on whichever component it was.

One failed check on a small component is cheap; a regression discovered only after a huge migration has landed is expensive.

## Why You Can't Skip Stages

Jumping straight from the stage where you only dare to "watch closely" to "run a thousand cloud agents" does nothing but burn tokens. The reason isn't complicated; one look at the relationship between adjacent stages makes it clear.

"Burning tokens" deserves to be unpacked. A thousand cloud agents using the same unverified skill is the same as copying the same mistake a thousand times; the bill grows a thousandfold, but what you learn from it is about the same as from running one agent. Worse, you still have to find that one mistake among a thousand reports.

Jumping straight from stage one to stage three is the most common impulse: verification isn't yet solid, but you throw the agent into the cloud first. The result is that it runs over there while you wait for a report on this side; the report says "not reproduced," and you have no idea whether it failed to find the entry point, failed to get the app running, or genuinely couldn't reproduce it. The value of the local stage is precisely that you can see; a failure you can't see can't be fixed.

Jumping straight from stage two to stage four is another impulse: it runs smoothly locally, so let it merge. But running smoothly locally only shows that it does the right thing while you're watching. When nobody's watching, will it skip verification, will it write "verified" in the report without actually having run anything? You don't know. The evals in Chapter 8 are what solve this problem: whether a skill is genuinely effective or only effective by luck.

Looked at the other way, people who go one stage at a time aren't slower either. It looks like a detour, but most of the time spent in the second stage goes into writing things that will later be reused as is, so it isn't really a detour. No stage's work is wasted: the control skill written locally is reused as is in the cloud; the skill polished in evals is the precondition for daring to turn on auto-merge. Every stage you climb is gathering material for the next one.

### The Chain of Trust Transfer

There is one more layer that's easy to miss: as you climb the curve, the thing you trust changes too.

At the start, what you trust is the author of the skill. Taking a skill from the internet and using it is, in essence, borrowing the author's engineering judgment: they think an agent should read the code before drawing conclusions, you find that reasonable, and your agent does the same. Next you start to trust the skill itself, provided you've run it on your own tasks and seen how it performs in your codebase. Only at that point does trust land on the agent: it works carrying a verified skill, and your trust in its output comes largely from that skill.

This chain explains something that would otherwise be a little odd: why some people can climb faster. Those who climb fast are borrowing judgments others have already made and skipping the stretch of figuring things out from scratch. But the last link in the chain has to be your own: only when the skill has run on your codebase do you truly trust it.

What to guard against on this chain is blind trust. You can borrow someone else's skill; a better approach is to fork it, read it until you understand it, and adapt it into your own. Everyone's engineering standards differ, and what really matters in a codebase differs too; someone else's skill is a judgment they made for their own codebase, and you should at least take a look at whether it suits you. Trust can be transferred, but you have to walk through the transfer yourself.

## Every Station Can Stop the Line

As you go up stage by stage, there's one rule that runs through all of them. Take the bug report automation line Chapter 10 builds for Inkwell: it's divided into three stations—triage, reproduce, fix—and the key to making that line trustworthy is that every station can stop the line. After checking the code and the history, the triage agent can rule "this isn't a bug, it's expected behavior"; the reproduce agent can fail to reproduce it; the fix agent can judge that the change is too risky. These are all useful outcomes, because they keep bad work out of the next station, and the further along you go, the more expensive correcting a mistake gets.

The right to stop also stays in human hands: the operator says stop, and every agent stops immediately and writes not another word. This rule belongs on the first line of any automation line. Chapter 10 expands on the details of the three stations; for now, just remember this rule.

## The Gates Before Auto-Merge

At stage four, who does the actual merging? In practice this has to be split into two tiers. One tier is verify-only: the agent verifies every PR, attaches a verdict, and you review and land it yourself in the morning. Only the other tier merges. Pass through the first tier before opening the second.

The merging tier has more gates than you'd imagine. The rules we set for Inkwell are written very firmly:

| Gate | Rule | Why |
|---|---|---|
| One owner per PR | The owner agent follows it from build to merge, but can't merge on its own verdict | What you own is the verdict, never the PR |
| The reviewer is never the author | The agent that rules on a change is never the one that wrote the code | The author checks "what I meant to do"; green CI and a review bot that nods don't count as a verdict, because neither runs the change the way a user would |
| Green CI alone never authorizes a merge | Only a clean verdict on the exact patch that's about to land authorizes a merge | Green CI covers a commit; a verdict covers a patch |
| Watching a PR stops at "mergeable" | Even with everything green, the PR-watching process doesn't merge | Merging is a separate decision; a nod from the repo owner (a human) is a wait, not an authorization |
| Loosening a gate requires a new sign-off | Raising a budget or adding an entry to the allowlist first requires proof from a verifier, then a fresh signature from you | The one who wants the light to turn green is the owner itself |

Back to that stage-four morning. What makes "PRs already on main when you wake up" safe to repeat is these gates. Gatekeeping before the merge wasn't handed over; only the act of merging was. It takes one sentence to say, and in the process it's one gate after another.

## Which Stage Are You In

You can hang the diagram on the wall; more useful is knowing where on it you stand. The three questions below correspond to three steps; wherever you get stuck is the stage you're in.

1. When the agent says "done," does it bring evidence you can re-check, such as tests it ran itself, a trace it captured, a screenshot it took? Or is there only a "this should work now," leaving you to run it yourself? If the evidence item is still empty, you're in the first stage.
2. Have you ever had an agent run an entire task unattended on your local machine? I mean the kind where you closed the terminal and went to a meeting, and when you came back it had already delivered the work, and delivered it correctly. If you haven't, you're still standing at the door of the second stage.
3. When was the last time someone found a problem on main in code that had been auto-merged? If that question made you pause because you've never let it auto-merge, then the third stage isn't finished yet; if the answer is "just recently," then the things holding up the fourth stage—verification, hard constraints, and those gates—still have gaps.

Once you've answered the three questions, your position is roughly clear. The position maps to the chapters too: if you're in the first stage, Chapter 3 covers how to say it clearly and Chapter 4 covers verification; if you're in the second stage, Chapters 5 through 8 cover exactly what's on your plate; at the third stage, Chapter 10 covers how to turn it into team infrastructure; for the daily routine of the fourth stage, Chapter 10 and Chapter 13 both come back to it. As for hard constraints, they should be added at every stage, and Chapters 11 and 12 cover them specifically.

Whatever stage you're in, what comes next is to start laying bricks from the step in front of you.

The curve isn't steep; you just can't skip stages.
