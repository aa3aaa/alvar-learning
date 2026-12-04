# Exam sheet

For an open-book exam, the learner builds one **exam sheet**: a page per question type that they read in the exam room. `teach` writes and updates it with them as tracks finish. It is the learner's own reference, so it has to be quick to read under time pressure.

## What goes on it

- **Worked examples, not templates.** Each question type gets one of the learner's own full answers, reworded and cleaned up to full marks, with a line saying where it came from ("my Practice I Q4 answer, 20/20"). Fill-in templates full of `[brackets]` are hard to read and get rejected; a real answer shows the shape just as well. Add "Copy the shape, not the words."
- **The part that varies.** Where answers differ from problem to problem (the "valid" bullet of an exchange argument, which coefficient a convolution reads off), add two or three short extra examples of just that part.
- **Checks.** End each section with a short numbered list of the learner's own recurring slips from the session logs and maps (watch items), phrased as checks ("Θ(...) holds a function of n, never the recurrence").
- **Marks and timing** in each section header (for example `20 marks: algorithm 8, correctness 8, running time 3, clarity 1; about 33 minutes`).
- **Quotable facts** the course allows without proof (named theorems, the allowed problem or matroid lists) as one short table, not a summary of the slides.

Do not put the answer to a question the learner has not yet attempted (a pending check, a timed question, a mock) on the sheet: the sheet shows the shape, and adapting it is the test.

## Format

- Keep the source as markdown in the course folder (`exam-sheet.md`), in plain-text notation the learner can also type in the exam (`Theta(n log n)`, `O(n^(log_2 3))`, `->`).
- Generate an HTML copy beside it with [`tools/sheet-to-html.py`](../../tools/sheet-to-html.py) (`python3 <repo>/tools/sheet-to-html.py exam-sheet.md exam-sheet.html`, needs `pip install markdown`): contents sidebar, typeset arrows and Greek letters, dark mode, one section per printed page. Learners who read HTML better than markdown open the HTML; regenerate it after every edit to the markdown.
- Look at the HTML once after a big change (render or screenshot it) to catch broken lists or stray italics.

## When to update it

- When a track's full-answer step is mastered, offer to add (or rewrite) that track's section from the learner's best answer.
- When the learner asks ("add this to the sheet"), add exactly what they pointed at.
- Record each change in the session log. Never delete a section without asking.
