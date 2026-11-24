# Codebase Design 04 — Seams & Adapters

> Source: [lecture](../../raw/lessons/05-codebase-design/04%20-%20Seams%20%26%20Adapters.md) · [code gist](https://gist.github.com/mattpocock/23c8f0a347255fded15e154300108033)

"Hard to test" needed a word. **Seam** (Michael Feathers, *Working Effectively with Legacy Code*; beloved of models since ~Opus 4.8): **the location where a module's interface lives**, where you can swap what's behind it. **Adapter** (Ports & Adapters): the concrete thing plugged in at the seam.

```
Loader → access.server.ts → Database             (no seam: tests would hit the real DB)
Loader → access.server.ts → seam ─┬→ Live DB
                                  └→ Test DB      (two adapters)
```
Legacy codebases **lack seams**; your first job when changing one is to put seams around the modules you touch.

**Example: the clock**
```ts
export function daysSince(iso: string): number {               // reads Date.now(): tests need fake timers
  const elapsed = Date.now() - new Date(iso).getTime();
  return Math.max(0, Math.floor(elapsed / 86_400_000));
}
export function daysSince(iso: string, now: Date): number {    // `now` is the seam: tests just pass a date
  const elapsed = now.getTime() - new Date(iso).getTime();
  return Math.max(0, Math.floor(elapsed / 86_400_000));
}
```
That's why the agent proposed `resolveAccess(db, …)`: **the db parameter is the seam.** Use your team's terms if you have them; the course sticks to these.

Prev: [03](03-searching-for-shallow-modules.md) · Next: [05 Making Legacy Code Testable](05-making-legacy-code-testable.md)
