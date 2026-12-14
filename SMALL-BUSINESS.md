# Small-business AI help

I work in manufacturing and used to manage a retail store. Both jobs taught me that the work is usually a pile of small, repeated tasks where one wrong number costs real money. That's where I think AI helps most, and where it can do the most damage if nobody checks it.

I'm open to hands-on AI help for local small businesses (manufacturers, retail shops, and service firms) and to community workshops on practical AI use. This page is separate from my job search; the main [README](README.md) covers that.

## How I approach it

Three habits run through everything in this repo:

1. Break a messy job into clear steps.
2. Check whether the AI actually got it right, with something other than the AI.
3. When the process breaks, fix the process.

## An example from my own setup

My AI plan's usage was running out fast, so I matched models to jobs: the strongest one only for code reviews, and a cheaper one for routine work. I'd start a client the same way, by looking at where the cost actually goes before changing anything. How I keep agents organized is in the [Nextimus case study](case-studies/nextimus.md#how-work-lands).

## A worked example: overdue invoices

[adaptive-inference](case-studies/adaptive-inference.md) is a prototype for the most common small-business chore I can think of: chasing late payments. Plain code works out who owes what, templates draft the reminders, and a person approves each one. The tool has no way to send anything. It runs on the owner's own computer with local models, so customer records stay there.

It's been tested only on invented companies. I haven't run it on a real business's records, and how it handles real customer email is unknown. A real engagement would start with a small trial on one owner's exports, with the owner approving everything.

## What I'd want to know first

What's the task, how often does it happen, and what does a mistake cost? A job that's repetitive, checkable, and cheap to get wrong is a good fit. One where a wrong answer goes straight to a customer needs a person in the loop.

To talk it over, email [kevinlewis.dev@outlook.com](mailto:kevinlewis.dev@outlook.com).
