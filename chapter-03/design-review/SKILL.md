---
name: design-review
description: Reviews a proposed architecture change against our
  decision records and the five Well-Architected pillars. Use when a
  pull request changes anything under infra/ or docs/decisions/.
---

# Design review

1. Read docs/requirements.md and every record in docs/decisions/.
2. List any accepted decision this change contradicts. Quote it.
3. For each of the five pillars, say what gets better and what gets
   worse. "No effect" is a valid answer. Do not invent one.
4. Check every service limit and price against official documentation
   using the Microsoft Learn or Azure tools. Link the page.
   If you cannot confirm a number, say so.
5. Estimate the change in monthly cost, in US dollars.
6. Finish with the three questions a sceptical reviewer would ask.

Do not approve or reject. A person decides.
