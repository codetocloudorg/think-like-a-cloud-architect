# Chapter 3: Frameworks, tools and one repository

## Listing 3.1: `mcp.json`

Connects an AI assistant to Microsoft's documentation server, so it can look things up instead of guessing. The server is free and needs no sign-in.

**To use it**

1. Copy the file to the top of your own repository and name it `.mcp.json`, with the dot. It's stored here without the dot so that it doesn't switch itself on.
2. Open your assistant in that folder. Many tools read this file, and some use a different name or place, so check your tool's documentation.
3. Ask a question that needs a source: "Check the current documentation and tell me whether zone redundancy on Azure Container Apps can be enabled after creation. Quote the sentence and give me the link."
4. Open the link it gives you.

**Watch for:** an MCP server is somebody else's software. Read what one can do before you connect it.

## Listing 3.2: `design-review/SKILL.md`

A skill that reviews a design change against your own decision records and the five Well-Architected pillars.

**To use it**

1. Copy the `design-review` folder to wherever your assistant looks for skills. Kettle Ridge uses `.agents/skills/`.
2. Change the paths inside it if your documents aren't in `docs/requirements.md` and `docs/decisions/`.
3. Ask: "Use the design-review skill on this pull request."

**Watch for:** it lists problems and asks questions. It doesn't approve anything, and that's on purpose.

## Listing 3.3: `repository-layout.txt`

One way to keep the requirements, decisions, diagrams, infrastructure and code of a project together. To create the folders:

```bash
mkdir -p rental-platform/{.agents/skills,docs/{decisions,diagrams,runbooks},infra,src,.github/workflows}
```

## Read more

- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [Agent Skills specification](https://agentskills.io/specification)
