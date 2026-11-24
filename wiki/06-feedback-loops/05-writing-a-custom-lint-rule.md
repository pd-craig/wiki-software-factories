# Feedback Loops 05 — Writing A Custom Lint Rule (exercise + solution)

> Sources: [lecture](../../raw/lessons/06-feedback-loops/05%20-%20Writing%20A%20Custom%20Lint%20Rule%20-%20Lecture.md) · [solution](../../raw/lessons/06-feedback-loops/05%20-%20Writing%20A%20Custom%20Lint%20Rule%20-%20Solution.md) · `search-built-with-sql-raw` → `custom-lint-rule`

`npm run check` passes, yet there's **SQL injection** in the courses search:
```tsx
conditions.push(sql.raw(`(title LIKE '%${search}%' OR description LIKE '%${search}%')`));
```
Searching `%') OR 1=1 OR ('` reveals the unpublished "Shipping with Docker and Kubernetes". Drizzle escapes by default, but **`sql.raw` skips escaping**. `sql.raw` has legitimate static uses, and built-in Oxlint can ban it but can't inspect its argument, so you need a **custom rule**.

**Exercise:** *"/retro There is a security leak in courses.tsx. Find it and fix it… I don't want to ban sql.raw… a highly targeted lint rule that prevents dynamic strings being passed to sql.raw. Look up how to write a custom Oxlint rule…"* Verify static strings pass and interpolation/concatenation fail.

> 🛑 Try it first.

## Solution (~38k tokens)
`lint-rules/sql-raw.js` → rule `sql/no-dynamic-raw`:
```js
const isStaticString = (n) => (n.type === "Literal" && typeof n.value === "string")
  || (n.type === "TemplateLiteral" && n.expressions.length === 0);
const isSqlRaw = (c) => c.type === "MemberExpression" && !c.computed && c.object.type === "Identifier"
  && c.object.name === "sql" && c.property.name === "raw";
// CallExpression: if isSqlRaw(callee) and arg isn't static → report
// "sql.raw() only accepts a static string. Pass dynamic values through the sql`` template tag, which parameterizes them."
```
AST rules look complicated but are **terse and token-cheap**, and agents are good at writing them. Fix: `or(like(courses.title, term), like(courses.description, term))`; the injection no longer works.

**When to use:** anything **detectable from the code alone**. `/retro` is good at deciding between automated review and a creative check like this.

Prev: [04](04-speeding-up-our-automated-checks.md) · Next: [06 Mutation Testing](06-mutation-testing.md)
