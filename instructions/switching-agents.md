# Switching agents

The point of the hub is that the agent is replaceable. Moving to a new tool should take one prompt.

## 1. Ask the old agent

~~~
Tell me all the routines and all the instructions you have. For each routine: its name,
schedule, the full prompt, what it reads, what it writes, and when it messages me. Then
list every standing rule you follow that came from my corrections. Leave out anything
that only applies to your own platform. Write it so a different agent could pick it up
tomorrow.
~~~

## 2. Paste it into the new one

~~~
You're taking over from my previous agent. Below are its routines and instructions.
Read my rulebooks ({Rulebook pages}) first; they win over anything below. Then set up each
routine on the same schedule. Before turning each one on, show me the prompt and schedule
and wait for my OK. Nothing goes out under my name without my click.

{paste here}
~~~

## 3. Check the first run

Watch one nightly sync and one morning brief. If the rows look like last week's, you're done.

## Why this works

Routine prompts stay short because the rules live in the hub, not in the prompts. If you find yourself rewriting a lot during a switch, move those rules into the rulebook so the next switch is easier.
