# Pruning the Glossary

<CommitMap packageManager="npm">
  <Commit id="seed-bloated-glossary">Start the lesson: `GLOSSARY.md` has grown an "Other terms" pile of implementation details and general programming terms</Commit>
  <Commit id="prune-the-glossary">See my solution: glossary pruned to domain terms, settled on Student and Enrollment</Commit>
</CommitMap>

Give an [agent](https://www.aihero.dev/ai-coding-dictionary/agent) a markdown file and it will eventually fill it with garbage. `GLOSSARY.md` is no exception, especially in a repo with a lot of churn and contributors who aren't using these [skills](https://www.aihero.dev/ai-coding-dictionary/skill).

The glossary in this project has picked up an "Other terms" section. Some entries are real domain language, and some don't belong. Your job is to prune it down and work out the right rules for doing so.

Pruning is an essential skill for working with domain language. The sediment here is modest. Real files can run to hundreds or thousands of lines of unused terms.

## Steps To Complete

### Reset To The Bloated Glossary

- [ ] Run the reset script

```bash
npm run reset seed-bloated-glossary
```

- [ ] Reset your current branch to the `seed-bloated-glossary` commit

![Terminal running npm run reset and selecting the seed-bloated-glossary commit](https://res.cloudinary.com/total-typescript/image/upload/v1791286371/ai-hero-images/rycwhhbugi31tarcqiet.png)

- [ ] Open `GLOSSARY.md` and read the new "Other terms" section

![GLOSSARY.md open in the editor showing the Other terms section](https://res.cloudinary.com/total-typescript/image/upload/v1791286372/ai-hero-images/mvp4hh2innpbmwv9zie8.png)

Read every entry. Ask yourself whether each one belongs in a glossary of this project's domain language, and why or why not.

### Prune With Your Agent

- [ ] Open your agent and start a `/grill-with-docs` [session](https://www.aihero.dev/ai-coding-dictionary/session)

- [ ] Ask the agent to prune `GLOSSARY.md` down to just the terms the project needs

```txt
Let's prune GLOSSARY.md down to only the terms we actually need.
```

Don't just accept its first answer. Work out the rules for what stays and what goes, and make sure the agent applies them to each entry.

### Check The Result

- [ ] Review the pruned `GLOSSARY.md`

You should end up with a sharp glossary that is ready to be used again. If you want to compare your result with mine, the solution is in the `prune-the-glossary` commit.

