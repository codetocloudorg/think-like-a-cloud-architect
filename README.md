# Think Like a Cloud Architect: the code

The code examples from the book *Think Like a Cloud Architect: Design decisions that hold up, from first requirement to AI agents*, by [Kevin Evans](https://kevinevans.tech).

Each file here matches a numbered listing in the book. Each chapter folder has its own README that says what the code does, what you need, how to run it and what to watch for.

## What's here

| Listing | File | What it is |
|---|---|---|
| 3.1 | [chapter-03/mcp.json](chapter-03/mcp.json) | Connects an AI assistant to Microsoft's documentation |
| 3.2 | [chapter-03/design-review/SKILL.md](chapter-03/design-review/SKILL.md) | A skill that reviews a design change |
| 3.3 | [chapter-03/repository-layout.txt](chapter-03/repository-layout.txt) | How to lay out a project repository |
| 4.1 | [chapter-04/main.bicep](chapter-04/main.bicep) | A SQL server with no passwords and no public access |
| 9.1 | [chapter-09/deploy-production.yml](chapter-09/deploy-production.yml) | A GitHub Actions deployment with no stored password |
| 9.2 | [chapter-09/map-queries.sh](chapter-09/map-queries.sh) | Two read-only queries that show what you have in Azure |
| 9.3 | [chapter-09/map-prompt.md](chapter-09/map-prompt.md) | A prompt that asks an agent to map your environment |
| 14.1 | [chapter-14/quote_extension.py](chapter-14/quote_extension.py) | An agent tool that keeps the rules in code, with tests |

[Chapter 5](chapter-05) has no listing of its own. Its folder links to Microsoft's hub and spoke and Virtual WAN examples.

## Start here

You can try the Chapter 14 example in a minute. It needs Python 3.9 or later, and nothing else: no Azure account and no packages.

```bash
git clone https://github.com/codetocloudorg/think-like-a-cloud-architect.git
cd think-like-a-cloud-architect/chapter-14
python3 -m unittest -v
```

## Before you run anything in Azure

- **Use a test subscription.** Never try an example for the first time in production.
- **Check the price first.** Anything that creates a resource can cost money.
- **Read the README in the folder.** Some values must be changed before the code will work.
- **Clean up afterwards.** Each README says how.

The examples are short so that you can see the idea. They leave out things a real system needs.

## What has been tested

| Check | Status |
|---|---|
| Python tests, Bicep build, JSON and YAML syntax | Run automatically on every change |
| Deploying the Bicep file, the workflow or the queries to a live Azure subscription | Not part of the automatic checks. Test these yourself first. |

## About the example company

Kettle Ridge Rentals is invented, and so are its people and its figures.

## Found a mistake?

Please [open an issue](https://github.com/codetocloudorg/think-like-a-cloud-architect/issues) with the listing number and what you expected to happen. Leave out passwords, subscription IDs and customer details.

## Licence

The code in this repository is under the [MIT licence](LICENSE). The text of the book is not included, and it stays under its own copyright.

This is an independent project. It isn't affiliated with or endorsed by Microsoft, GitHub or any other company named here.
