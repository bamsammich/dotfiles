# Corpus rules

Load this file before reading the corpus in Phase 2, and again before writing to it at Deliver.

## The corpus

**Standing instructions.** The user may set the corpus in the request or in standing instructions, such as a `CLAUDE.md` file or memory. Either way, they can name a folder or a server as the corpus. The request wins over standing instructions.

**Which corpus.**

- **Named corpus server.** If the user named a documentation-search server as the corpus and its tools are reachable this session, that server is the corpus for the run. Read from it and write to it, and leave the corpus directory alone.
- **Named but unreachable.** Say so in Deliver, and use the corpus directory for this run.
- **Otherwise.** Use the corpus directory.

The line format and the reading and writing rules are shared. Only storage and search differ between the two.

**Line format.** Each line holds one fact, as date | version or `-` | kind tags | one-sentence fact | public URL:

```
- 2026-11-07 | v1.31 | tags: ops, deploy | Node drains with --disable-eviction bypass PodDisruptionBudgets. | src: https://kubernetes.io/docs/...
- 2026-12-01 | RETRACTED | tags: ops, deploy | Node drains with --disable-eviction bypass PodDisruptionBudgets. | reason: <why> | src: <URL>
```

**Reading.**

1. Search by a topic keyword together with a kind tag or domain name. Take at most about 30 matching lines per query. Lines are appended in date order, so in the directory take the last 30 matches.
2. Also search once per domain for `RETRACTED`. Drop any fact that has a later `RETRACTED` line with the same fact text.
3. A fact enters the packet as `observed`, with `src: corpus: <domain file or document> (<original URL>)`. It enters as `unverified` instead, until you re-check it, in either case:
   - the line names a version different from the one this problem's stack uses;
   - the line is older than 365 days.
4. Server content that is not in the line format, such as a manual or a crawled documentation site, enters as `observed` with `src: corpus: <document §section>`.

**What gets written.** You are the only writer, and you write once, just before Deliver.

- **Qualifies:** only generic packet entries that are `observed` and whose public URL you opened and confirmed this run. An `observed` entry read from the corpus qualifies only after a re-check. Your own research qualifies, and so do facts from scouts, research subagents or proposers once you confirm them.
- **Never written:** `inferred`, `unverified`, `user-stated` or unconfirmed entries, and corpus lines this run did not re-check.
- **Retractions:** if this run proved a corpus fact wrong, write a `RETRACTED` line for it, with the same tags.
- **Re-checks:** an `unverified` corpus fact that this run re-checked against its URL becomes `observed` and gets a new dated line.
- **Duplicates:** search before writing, and skip a fact already present with the same date, version and source. Re-checks and retractions are always written. A rare duplicate line is harmless.
- **Never edit or delete.** Never change or remove a line, file or document already in the corpus. Corrections go in as new lines.

## Corpus directory

**Location.** Work out which kind of session this is.

- **Local:** the session's own filesystem is the user's computer, as in Claude Code or the desktop app running locally.
- **Cloud:** anything else.

Then build the candidate list, in this order.

1. A folder the user named for the corpus. A folder they named only for saving the design does not count.
2. On a local session: `~/.claude/design/corpus/`.
3. On a cloud session, `<connected folder>/design/corpus/`. Unless the user named the folder for the corpus, ask once before creating a corpus there, and when several folders are connected, ask which one. If no person is present, skip this candidate.
4. `~/.claude/design/corpus/` in the cloud workspace. This location is temporary.

Pick the location by these rules.

1. Use the first candidate that already contains a corpus: a directory holding a `*.md` file whose first line is the domain header line.
2. If none does, use the first candidate that applies.
3. Never use a candidate inside a git work tree. Run `git -C <nearest existing ancestor of the candidate> rev-parse --is-inside-work-tree`. If it prints `true`, skip that candidate.

Create the directory if it is missing. If the chosen location is temporary:

- copy in any corpus files the user attached to this run;
- report changed files in Deliver.

**Files.**

- Keep one file per domain, named with the lowercase kebab-case canonical product or field name: `kubernetes.md`, `postgresql.md`, `redis.md`.
- Before creating a file, list the directory and reuse an existing file for the same domain.
- Write the header line `# <domain>: generic domain facts, public sources only` only when creating the file.

**Searching.** Grep the domain files. Never read a whole file.

**Writing.**

- **How.** Append only, with one quoted heredoc per file: `cat >> <file> <<'CORPUS_EOF'`. The quotes stop the shell from expanding `$(...)` or backticks in fact text. Pick a delimiter that appears in none of the lines.
- **No shell append.** If none is available, write nothing. Never write a whole file over a corpus file. List the lines in Deliver, so the user can add them.

## Named corpus server

**Searching.** Use the server's search tool. Pass `RETRACTED` and domain names as ordinary query terms.

**Writing.** A server holds documents, so each write is a new document, made in these steps.

1. For each domain with lines to write, create one new markdown file named `<domain>-facts-<YYYYMMDD-HHMMSS>.md`. Its first line is the domain header line from the corpus directory rules, followed by the fact lines.
2. Put the file where the server's add tool can reach it. Follow that tool's own description, for example a library folder it names. Never overwrite an existing file; the timestamp keeps the name new.
3. Add the file with the server's add tool. If the add tool cannot reach any place you can write, use the server's upload tool instead, for example an upload link sent with `curl -T`, when it has one.
4. Never pass a URL to the add tool as a fact write. The server may fetch or crawl the URL, and the facts would not be stored.
5. Ingest may run in the background. Check its status once, just before Deliver, and report whether each add is queued, done or failed. Never wait for it.
6. If no write path works, write nothing to the server or the directory. List the lines of every failed add in Deliver, so the user can add them.

