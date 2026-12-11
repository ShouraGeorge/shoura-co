THE WIN ENGINE — CLAUDE SKILL
=============================

What this is
------------
A skill file that teaches Claude the method in the book, so it applies it to your
actual tender instead of giving generic proposal advice.

With it installed, you can say "I've got a tender pack, where do I start" and Claude
will run the four passes in the right order, quote clauses instead of inventing them,
mark what it could not find as NOT STATED, and tell you which parts you still have to
verify yourself.

It also refuses one thing on purpose: it will not draft a message to a person you are
building a relationship with. Those messages are read closely by one person, and generic
wording does the most damage there.


How to install it
-----------------
The file you need is SKILL.md, in this folder.

Claude apps and claude.ai
  Settings > Capabilities > Skills > upload SKILL.md
  (Wording varies between versions. Look for Skills.)

Claude Code
  Put the file at  .claude/skills/win-engine/SKILL.md
  in your project, or in ~/.claude/skills/win-engine/SKILL.md to have it everywhere.

Any other assistant
  SKILL.md is plain text. Open it, copy the whole thing, and paste it at the start of a
  conversation as your instructions. You lose the automatic triggering and keep the method.


A note on the file format
-------------------------
SKILL.md has to be a .md file — that is the format skills are loaded from, and renaming it
stops it working. It is plain text: Notepad, TextEdit or any code editor will open it, and
so will Word if you tell it to open all file types.


What it does not do
-------------------
It does not decide whether to bid, price anything, contact anyone, or submit. Those are
decisions and relationships. It reads, extracts, drafts and criticises — and everything it
produces is something you read before anything irreversible happens.


The Win Engine · Shoura George · shoura.co/win-engine/toolkit
