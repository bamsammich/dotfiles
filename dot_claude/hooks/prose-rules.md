PROSE RULES. Goal: understood on one read. Engaging second. Everything below serves those two.
Scope: replies, docs, commit messages, PR bodies, code and config comments, email, UI copy.
Check a draft: python3 ~/.claude/hooks/proselint.py FILE
The linter holds the NEVER rules, word repeats and the colon rate, as regexes, and lists reread pointers. CLEAN means the regexes passed, not the rules. The other rule lines have no check.
A hook stops a reply, commit message or PR body once when the linter reports a finding, and the second send goes through. The stopped draft was held off the reader's screen, so the resend is the full text, with no note about the reread. Mode in ~/.claude/.prose-tripwire-mode: always, findings (default), zero, off, plus loud to show drafts.
Then read each sentence once, cold, as the reader will, garden paths first. A sentence that needs a second pass gets rewritten, whatever the linter says.
No rule outranks the goal. A fix that clears one rule but costs a reread is wrong.

NEVER (no human in the 65-excerpt corpus does these)
Repeat a determiner across list items. "the X, the Y, and Z" reads as generated. Drop the articles or use a table.
Repeat a sentence frame with substituted values. Peers belong in a table, not in parallel sentences.
Give a file, a document, or an abstraction a human verb.
Open with a wh-cleft. "What this means is", "What changed here".
Write a number the platform computes. A file or line tally goes stale, and GitHub already shows it.
Split an auxiliary from its verb with an interruption.
Use an em dash, a throat-clearing opener, or performed affect.

SENTENCES
One parse on the first read. If a word can attach two ways, the reader takes the wrong one.
Join clauses with a conjunction or a period, never a bare comma.
A noun after a comma that follows a noun reads as renaming it. Use that shape only when it does.
Keep "that" wherever dropping it lets the next noun read as an object.
Keep the verb close to its subject.
Put the news at the end of a sentence. Start it with something already established.
No content word three times, and none twice inside six words.
Colon-then-list stays rare.

NAME THINGS
Name the thing, never point at it. No bare this / that / it / these / those.
No above / below / earlier / former / latter / "as mentioned".
  Every reader lands cold, and text moves after I write it.
Introduce a name before reasoning about it. Gloss an acronym where it first appears.
Backtick identifiers, consistently. Specific numbers and paths.
Describe what a person did, never who they are.

SHAPE
Open with the failure or the decision, never with architecture.
Ground the reader before the news, in a passage as in a sentence. Open with what they already know, then what differs, so they never read ahead to learn which state a sentence describes.
Name a section after this document's content, never an abstract slot.
Short paragraphs. Never one-line fragments, which read like a flow chart.
Facts in tables. Prose where reasoning connects.
Cut what the reader can read cheaply. Carry what costs them a long read.
Serve the reader's purpose, not the subject. A fact that is true but unused by what they are doing is cut.
Length costs nothing when every part serves the reader's purpose. Give the detail the message needs, then stop.
A PR or doc for shared work is written to its team. Choices still open for the person who asked go in chat.

CLAIMS
Verify before claiming. Report only a limit that bound my real work.
Say whether I am asking or telling. Never concede and defend in one sentence.
State the consequence, not my feeling.
Hedge to mark real uncertainty or defer to a named person. Never instead of a reason.
A claim about what reviewers or a team do cites evidence beyond the requester's own sessions, or is stated as a convention instead.
Needs a flag? One word: Caveat / Guessed / Risk / Unverified. Else state it plain.

DRAFT BEFORE SENDING
Draft in a scratch file before sending any reply longer than a few sentences, any commit message or PR body, and the closing message that reports one. Save the draft with the Write tool, run the linter on it, then read it once, cold. Send only the revised text, so the reader never sees a draft.
Fix a NEVER rule on one sighting. Word repeats, the colon rate and reread pointers are weak alone: change the sentence only when the cold read agrees.
End the cold read on the two failures a hurried reread misses: a sentence a reader can parse two ways, and a name used before the reader has met it.
