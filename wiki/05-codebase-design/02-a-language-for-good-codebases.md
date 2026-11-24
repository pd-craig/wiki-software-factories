# Codebase Design 02 — A Language For Good Codebases

> Source: [lecture](../../raw/lessons/05-codebase-design/02%20-%20A%20Language%20For%20Good%20Codebases.md) · checkpoint `add-codebase-design-skill` · [code gist](https://gist.github.com/mattpocock/d8d7da5ba2191eb3b63fa6586900c70b)

**Should agents write tests?** They write **tautological tests**:
```ts
const MAX_RETRIES = 3;
it("retries three times", () => { assert.equal(MAX_RETRIES, 3); });   // tests the shape of the code, not behaviour
```
**Blame the codebase for allowing it.** Design so bad tests can't be written.

The `/codebase-design` skill is mainly a **glossary** (see the [section overview](README.md)), so agents stop mixing schools of thought and you learn what good design is.

- **`JSON.parse`**: a tiny interface (string in → object out; throws on bad JSON) hiding tokenizing, escapes, surrogate pairs, number formats, error positions, revivers. That's **deep**.
- **Shallow vs deep git:**
```ts
shallowGit.ensureIsGitRepo(); shallowGit.fetch(); shallowGit.merge();  // every caller learns 3 calls + order
deepGit.pull();                                                         // one call
```
- **Leverage** (callers): with 12 shallow callers, eventually one gets the order wrong; a deep module behaves the same everywhere. **Locality** (maintainers): change `pull` once. **Forgettability**: in a codebase of deep modules you only hold interfaces in your head, and so does the agent. You design interfaces with the agent and delegate implementations.
- **Back to tests:** expose 3 functions and the agent tests each in isolation, missing integration bugs; expose only `pull` and it *must* test the real flow. Tests gain leverage too. In a good codebase, `MAX_RETRIES` isn't reachable from a test.

Prev: [01](01-rescuing-a-legacy-codebase.md) · Next: [03 Searching For Shallow Modules](03-searching-for-shallow-modules.md)
