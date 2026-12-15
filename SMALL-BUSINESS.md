# Small-business AI help

You draft a reminder for a $287.50 invoice. Before you get around to sending it, the customer pays. Does your reminder list know that?

I directed AI agents to build a prototype that checks the books again when you approve a reminder. In this [two-minute walkthrough](https://github.com/VeinkWiles/applied-ai-portfolio/tree/main/demos/adaptive-inference), you can try approving the soccer club's reminder and see why the program refuses. The shop and customers are fictional. The walkthrough shows saved results from the program.

I work in manufacturing in Green Bay and used to manage a retail store. If there's a task you'd like to spend less time on, tell me how often you do it and what a mistake would cost. We can use that to decide whether a small trial is worth your time.

To talk it over, email [kevinlewis.dev@outlook.com](mailto:kevinlewis.dev@outlook.com).

I help local businesses test whether AI can take some of the repetitive work off their hands. That includes manufacturers, retail shops, and service firms, and I'm open to community workshops on practical AI use. This page is separate from my job search; the main [README](README.md) covers that.

## How I approach it

Three habits run through everything in this repo:

1. Break a messy job into clear steps.
2. Check whether the AI actually got it right, with something other than the AI.
3. When the process breaks, fix the process.

How I keep agents organized is in the [Nextimus case study](case-studies/nextimus.md#how-work-lands).

## A worked example: overdue invoices

[adaptive-inference](case-studies/adaptive-inference.md) is a prototype for the most common small-business chore I can think of: chasing late payments. Plain code works out who owes what, templates draft the reminders, and a person approves each one. The tool has no way to send anything. It runs on the owner's own computer with local models, so customer records stay there.

It's been tested only on invented companies. I haven't run it on a real business's records, and how it handles real customer email is unknown. A real engagement would start with a small trial on one owner's exports, with the owner approving everything.

## What I'd want to know first

What's the task, how often does it happen, and what does a mistake cost? A job that's repetitive, checkable, and cheap to get wrong is a good fit. One where a wrong answer goes straight to a customer needs a person in the loop.
