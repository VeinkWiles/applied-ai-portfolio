# Adaptive inference: demo

A recorded walk-through of real program output on made-up data. Everything in this folder is safe to publish; nothing else from the project is needed.

## Overdue invoices

A fictional sign shop finds out who owes it money, approves reminders and reads the answers. It takes about two minutes.

![Recorded walk-through of the overdue-invoice steps](overdue-invoices.gif)

- `overdue-invoices.html` is the click-through version: one file that loads nothing from the internet. GitHub shows it as code; download it and open it in a browser, or serve it with GitHub Pages.
- `overdue-invoices-1-the-books.png` to `overdue-invoices-6-next-round.png` are pictures of its first six steps.

![An approval is refused because the customer has paid](overdue-invoices-4-approval-refused.png)

*The soccer club paid after its reminder was drafted. Approving makes the program read the books again, and it refuses.*

![Three replies, one with a wrong label](overdue-invoices-5-replies.png)

*Every reply pauses the customer, even when the suggested label is wrong.*

## Please say this wherever the demo is shown

- The shop, its customers and their messages are made up. No real business has used the program yet.
- The results come from a real run. The buttons show saved results; the page does not run the program or an AI model.
- The program never sends anything. A person approves each message and sends it.
- The wrongly labeled reply was picked on purpose, from our tests, because the program gets it wrong.
- The test figures on the last step come from made-up companies and messages the project wrote itself.
