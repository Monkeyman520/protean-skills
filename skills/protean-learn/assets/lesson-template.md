# Project lesson

Use a descriptive heading and the four core fields. Replace the example with verified project facts. Keep the entry short enough to use at the decision point.

## Compare directory identities on Windows

**When:** Checking whether a Git root and a runtime working directory refer to the same location on Windows.

**Do:** Compare the resolved directory identities rather than the two raw path strings.

**Why:** A short path and an expanded path can denote the same directory.

**Evidence:** A controlled comparison identified the same directory under both names; the isolated repository check then passed.

**Limits:** Matching roots does not establish ownership of changes or permission to commit.

---

Add a stable ID, scope, status, source pointer, last verified version, related control, or replacement link only when it helps retrieval or maintenance. If a nearby test already makes the reasoning obvious, prefer that source over another copy. Do not store a lesson just because this template exists.
