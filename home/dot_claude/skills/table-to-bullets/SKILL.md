---
name: table-to-bullets
description: Use this skill whenever the user wants Markdown tables rewritten as nested bullet lists in a .md file, whether they say "convert", "flatten", "redo", "rewrite", "replace" or "get rid of" the tables. It applies to a single table or several, including follow-ups like "do the same as the other files". Trigger when tables render badly, wrap poorly, are too wide for a wiki or editor, or are hard to read or diff, and the user wants bullets or sub-bullets instead. Each row becomes a main bullet from column 1, and the other columns become labelled sub-bullets. Do not use it for other table work: summarizing, sorting, adding tables, or converting to CSV, HTML or other formats.
---

# table-to-bullets

Rewrite every Markdown table of a file as a nested bullet list. Do the edit with a short script, not by hand: tables carry many cells, and a script cannot drop or reorder one.

## The rule

For a table with a header row and more than one column:

- Column 1 of each row becomes the main bullet.
- Each other column becomes a sub-bullet indented by two spaces, written `Header: value`. The header prefix keeps the meaning of the value once the header row is gone.

```markdown
| Users | Monthly | Annual |
| --- | --- | --- |
| 10 | $30 | $360 |
```

becomes

```markdown
- 10 users
  - Monthly: $30
  - Annual: $360
```

## Details that matter

1. Keep cell text exactly as written (links, code, formulas, UNVERIFIED flags). Only the structure changes.
2. When column 1 holds a bare value that is meaningless alone (a number such as `10` under a `Users` header), append the header in lowercase to the main bullet: `10 users`. When column 1 is already a label (`Basic plan, first 5 users`), leave it alone.
3. Tables with a single column are not covered by this rule. Leave them and mention them.
4. Match the separator row with a regex such as `^\|[ \-:|]+\|$`, so both `| --- |` and `|---|` styles convert.
5. Convert every table in the file, not just the first. Leave fenced code blocks untouched: a pipe table inside a fence is an example, not a table.
6. Keep the blank line before and after the new list so the surrounding paragraph does not merge into it.
7. Keep the file's trailing newline and line endings as they were.
8. If the surrounding prose says "the table below" or "this table", say so in the final reply rather than rewording it silently.

## Method

1. Read the file and count the tables.
2. Run a script (Python is fine) that rewrites them, reading and writing UTF-8 with `newline=''` so line endings survive.
3. Check that no line starts with `|` outside fences, and that the number of bullets equals the number of data rows.
4. Report which tables were converted and anything left as is.

Do not commit unless asked. If the repo blocks edits on the main branch, create a feature branch first.
