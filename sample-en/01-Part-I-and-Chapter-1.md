# Part I. The Personal Loop: From Supervising to Overseeing
The six chapters in this part are about one person's loop: from the supervisor pasting a screenshot for the 7th time on a Friday night to the overseer who only spot-checks on main. First you recognize the dilemma (Chapter 1), get the trust curve and two principle models—the limiting step and managerial leverage (Chapter 2), learn to say it clearly (Chapter 3), give the agent the ability to verify (Chapter 4) and a feature map (Chapter 5), and finally learn to understand what it is doing (Chapter 6). Each chapter stands on the conclusion of the one before it; read them out of order and it is easy to read "hard constraints" as "more annoying rules."

# Chapter 1. The Supervisor's Dilemma: Why Agents Made You Busier

## Friday Night, Pasting a Screenshot for the 7th Time

It's ten o'clock on a Friday night, and you're still sitting at your computer. On the left side of the screen is a dev build of Inkwell; on the right is the agent's chat window. That afternoon a user submitted a piece of feedback: "Typing in search lags." You threw it at the agent verbatim, and a few minutes later it replied: fixed, and it added a test while it was at it.

You open the app and type a few characters into the search box. It lags. Exactly the same as before.

So you take a screenshot, copy the error from the console, and paste both into the chat. The agent answers "Got it, I've really found it this time," and makes another round of changes. You try again; it still lags. Another screenshot, another paste. By the 7th time, you've started to wonder whether it's fixing the bug or you're being its eyes and hands.

By the way, Inkwell is the example app this book uses from beginning to end: a desktop Markdown note-taking app written in Electron, React, and TypeScript. Your project probably looks nothing like it, but the loop of "screenshot, paste the error, another round" should be familiar.

## You Saved Writing Time, Then Spent It on Review

Many people who have written code with AI have had the same experience: the time spent writing code did go down a little, but the time spent reviewing and correcting went up by more. Writing time saved; review time added. Whether the books balance in the end depends on whether the second half can be saved too.

Why does this happen? Take a task apart and it becomes clear. The agent's segment is "writing": read the requirements, dig through the code, generate the changes. That part really is fast. But between "written" and "done right" there is still a step: someone has to run it in the real app and confirm that the result is actually correct. If nobody picks up that step, it falls to you automatically.

So your role quietly changes: you become the verifier—run the app, look at the result, take a screenshot, paste the error, run it again. When there is no verification capability, the human is the verifier, and the human is the bottleneck. Later we'll call this "the bottleneck is the verifier," and it is the key to understanding that Friday-night exhaustion.

The problem is that the verifier's job is serial. One agent is waiting for your screenshot, another agent is also waiting for your screenshot, and the one or two chat windows are all you can take care of at once. You write less code by hand, but you're no less busy; you've simply moved from being the person who writes the code to being the eyes and hands for the agent.

### Things That Look Like Solutions

Most people try a few things at this point. One is to write longer, more detailed prompts that list every pitfall they can think of. Another is to have the agent write a design spec first and only let it proceed after you've reviewed it. A third is to switch to a stronger model, or to break the task into smaller pieces.

Each of these has its use, but none of them touches the core of that Friday-night loop. However detailed the prompt, once the agent says "fixed," the person running the app and looking at the result is still you. However strictly you review the design spec, it only governs "what to do," not "whether it was done right." However strong the model, what's strong is "writing," and you're stuck on "verifying." Writing a spec first and reviewing it is also a common path, and there are two layers to separate here: getting the goal and the context clear up front is a layer worth keeping; reviewing an abstract implementation plan has a less reliable payoff, because the holes in a plan usually only show up once the code runs, and open questions are better answered with prototypes and code. Chapters 3 and 6 will unpack these two layers. Whichever path you take, you end up back at verification.

So the question can be rephrased: is there a way for the agent to discover its own mistakes? The answer to that question is the verification Chapter 4 covers.

## How an Agent Loses Your Trust

Next, you watch more closely. That's natural: last round it said "fixed" and it wasn't, so of course this round you look a few more times. But while you're watching, a few things will give you headaches.

One is guessing. You say "search lags," and without looking at the search code, it starts changing things based on the most common case. If the guess is right, that's luck; if it's wrong, that's another round of screenshots.

Another is making things up. You ask it to explain the cause of the lag, and it gives you an analysis that sounds very plausible: which function, which re-render, which dependency. You go look at the code and find that the function doesn't exist at all, or has nothing to do with the problem.

The most damaging one is that it is very confident. The 1st time, the 10th time, the 100th time, it announces "found the culprit" in exactly the same assured tone. The tone never changes, but the result misses again and again. By the hundredth time you hear the agent confidently declare it has found the culprit and it turns out not to be, a great deal of your trust is gone.

There is one way to confirm whether it's analyzing or guessing: open its tool call log. A very typical scene: the agent confidently asserts "it has to be this spot," but when you look through its tool call log, you find it never read the code you assumed would be affected. Once you've seen that scene, you'll put a question mark next to even the most confident analysis. Chapter 7 turns this kind of observation into a skill; for now, just remember the feeling.

These three failures of trust add up to a single conclusion: **an agent saying "I did it right" and an agent actually doing it right are two different things.** The former is only a piece of text; the latter requires evidence. And without verification capability, the only one of the two the agent can hand you is the former.

## The Cost of Distrust: You Become a Micromanager

Once trust has drained away, what happens next is a story management has known for a long time. If you lead an engineering team but don't trust the people on it, only one way of working is left to you, and it's called micromanagement. You spend a great deal of time staring at your reports' screens, checking whether the work is good and whether anyone has shipped a bug to production.

Move that analogy over to the agent and every detail lines up. You read its diff line by line, more closely than you review a colleague's code. You ask "are you sure?" over and over, knowing the question buys you no more certainty. The tasks get broken into smaller and smaller pieces, and each step waits for your nod before it goes on. These are the classic symptoms of micromanagement, except that the "report" being managed is an agent that doesn't tire, doesn't get annoyed, and isn't unhappy about being watched.

A person who is micromanaged long enough will leave; an agent won't, so this state can go on indefinitely. That is exactly what makes it dangerous: nothing will remind you to stop, and your time leaks away in it bit by bit. You're busy, the agent is busy, and the features that actually ship don't increase.

## The Ceiling on Parallelism Isn't the Model, It's Your Trust

So why not just run more? Let three, five, ten agents work at once, and however large the review load, it gets spread out, right?

The answer is no. When people first started writing code with agents, they were all deeply "in the loop": working closely with one or two agents, watching every output, adjusting prompts nonstop, with no room to parallelize any further. There is only one reason, and it has nothing to do with model capability: if you don't even trust one agent's output, how could you possibly run a hundred?

That sentence deserves a pause. We're used to attributing the ceiling on parallelism to the model: whether the context is long enough, the reasoning fast enough, the tools numerous enough. But in real work, the wall you hit first is usually a different one: every additional agent is one more source of output that you have to verify. Your verification capacity hasn't changed, so the number of things you can verify in parallel hasn't changed either. However strong the model, it only makes "writing" faster; the bottleneck stays stuck on "verifying."

This also explains another common illusion: "since I started using agents, my productivity has gone up." Look at a single task, and it really is faster; but the number of tasks you can fit into a day hasn't increased, because every task ends with a stretch of time where you verify it yourself. The productivity gain gets stuck at you.

So the ceiling on parallelism comes down to how much you trust the agent. Trust one, and you dare to run one; trust a hundred, and only then do you dare to run a hundred. And trust can't be bought and can't be waited for; it can only be built up little by little.

## The Bottleneck Moved to What You Give It

The word "bottleneck" has come up again and again in the previous sections: the human is the bottleneck, the bottleneck is stuck on verification, the ceiling on parallelism is trust. This conclusion can be pushed one step further, and a game is a good way to show it.

The game is called Factorio. The opening is all manual labor: swing a pickaxe to mine iron, copper, and stone, then put the ore into the furnace by hand. But what the game really wants you to do is automate—build drones, lay train tracks, launch rockets to other planets, so that machines do the mining and machines do the smelting, and further on, so that you build "machines that make machines." The pickaxe should have been put away long ago.

An engineer's situation looks a lot like that opening. Until not long ago, the engineer was the one holding the pickaxe: writing code line by line, refining logic and details to the extreme, assembling the complex machines that run the whole world today. What AI brings is the invention of automation itself—the ore that could once only be mined by hand can now be mined by a rig you build; the machines that could once only be assembled by hand can now be built by machines that make machines.

So once the pickaxe is put away, does the player sit idle? Quite the opposite. In that game, you still have to keep refactoring, extending, and improving every section of the factory so that it runs smoothly and scales. You stop thinking about how to swing each shovel and start thinking one level up: how to lay out the whole production line, where it will clog, where to start looking when something breaks. Managed badly, the factory becomes inefficient, keeps breaking down, and needs a human to intervene all the time.

That is where the bottleneck lands. Models have gotten strong enough that **the bottleneck moved out of the model itself long ago and into what surrounds it**—you, and everything you give it: rules, skills, context, internal retrieval tools, the way you prompt it, and much else. Given the right context, an agent is entirely capable of writing code that is better and faster than what you would write by hand.

Seen this way, the verification discussed earlier is just one of the "things you give it." The bottleneck moving to you sounds like bad news, but it's the reason this book exists: you can't change the model, but everything you give it is something you can change. I tend to think of these agents as "cyborgized doubles": make a copy of you and your colleagues, then turn the knowledge and the scars you've accumulated over the years designing systems and writing code by hand into rules, skills, and context, and hand them to those doubles.

Incidentally, the word "factory" is easy to dismiss as marketing talk; don't take it too seriously. What deserves to stay from this metaphor is the two ideas that "the bottleneck moves, and the factory always needs refactoring"; Chapter 14 comes back to them. In the end only one question remains: will you help the factory grow, or will you keep a tight grip on the pickaxe.

## Being Busy Isn't Your Fault, and It Isn't the Model's Either

Pull the threads from the previous sections together and the conclusion is fairly clear: you were so tired on Friday night not because you don't know how to use the tools and not because the model isn't strong enough, but because two things were missing.

One is **verification**: give the agent the ability to run the app, look at the result, and gather evidence itself, and you no longer have to be its eyes. Chapter 4 explains why verification is the most important capability, and Chapter 5 explains how to make sure the agent can find its way around inside the app.

The other is **hard constraints**: let the codebase turn bad patterns into hard failures on its own, so that even if the agent wanted to write something wrong it couldn't get it in, and you no longer have to rely on line-by-line reading to stand gate. Chapter 11 explains why greenfield projects get out of control, and Chapter 12 explains how to put constraints in layers and make them hard.

These two things have one thing in common: they both move "checking" off you and into the system. Verification has the agent check itself; hard constraints have the codebase check for you. You go from being the inspector at every step to being the person who sets the inspection rules.

Before these two, there is one more step: Chapter 3 covers how to say it clearly, because when an agent gets something wrong, it's often because what it read was wrong. Once verification is in place, supervising an agent that's faster than you is Chapter 6; for the work of writing experience down and then confirming it actually works, Chapter 7 covers skills and Chapter 8 covers evals. Chapter 10 covers how to move what you got running locally to the cloud so that a triage agent takes bug reports for you; Chapter 13 covers how to let it work while you sleep. Chapter 14 assembles all of this into a 30-day roadmap and an ROI calculation. The example that runs through all of it is the Inkwell from the beginning: its control skill, feature map, eval task cards, and CI rules appear one after another starting in Chapter 4. You don't need to be writing a note-taking app too; just follow the shape and swap in your own project.

There is a reason for this order: first let people dare to let go, then make the experience stick, and put the codebase and scaling after that. Skip any stretch of it and you'll have to make it up later.

By the end of this road, your work will look very different from today: more like a head chef in a restaurant, who hands the actual cooking over and is responsible for designing the kitchen and assigning tasks to the different stations. On Friday night, you won't have to sit there taking screenshots.

Before setting out, answer one question honestly: when was the last time you merged an agent's PR without looking at the process, only at the result?
