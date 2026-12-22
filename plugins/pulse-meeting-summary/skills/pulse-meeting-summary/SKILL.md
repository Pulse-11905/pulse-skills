---
name: pulse-meeting-summary
description: Turn rough notes from a Pulse 11905 team or mentor meeting (סיכום פגישת קבוצה / מנטורים) into a branded Hebrew Google Doc summary with task, owner and due-date tables.
---

# Pulse 11905 meeting summary

Produce a Hebrew, right-to-left Google Doc in the Pulse format from rough notes, a transcript or an existing messy doc. Always start from the template: it carries the logos, fonts and table styling. Never rebuild the design by hand.

## Resources

- Template doc ID: `19vHHPhmQJIaXpvwuSxJYuEXKnWL3W85uRPP_Gg59RlI`. Copy it; never edit it.
- `assets/template.docx`: the same template as a file, for users who cannot open the Drive one.
- Drive folder for summaries: `12JoPGw3Vxo80UtSJ83q21xgBvgKIaI_m`
- Finished examples, for structure only: `17YpX1ruKACKYFyqzZIP80m5qfAC_76U0bUXgVif_TsQ` (short), `1-gHyUriMHv3oJ2kl8clvkVU2TY8K1kviTQhOgrc2ORE` (long, with calendar). Their AMIT logo is the old black one; the template's brown one is correct.

Requires the Google Drive and Google Docs connectors. If they are missing, say so and give the content in chat using the same structure.

## 1. Organize the content

1. Identify the meeting type and date. Team meetings are normally on Tuesday and mentor meetings on Sunday evening. If the type is unclear, ask. If no date is given, use today's date and say so.
2. Sort the notes into:
   - **Decisions and updates**: short bullets, no owner needed.
   - **Tasks**: anything someone has to do. Each has a task, an owner and a due date.
3. Group tasks into sections, urgent first. Use only sections that have content.
   - Team meeting: לשבוע הקרוב, מכניקה, תוכנה, אלקטרוניקה, שרטוט, אסטרטגיה, מדיה וקהילה, נקודות פתוחות
   - Mentor meeting: דחוף לשבוע הבא, לוגיסטיקה, מנטורים, מגרש, ייצור, אפליקציה, צוותים והכשרות, נקודות פתוחות
   - These are defaults. Rename or merge them to fit the notes. The template has 8 sections; merge small ones rather than exceed that.

### Content rules

- Never invent an owner, date, attendee or decision. Use `—` for a missing owner or due date and list the gaps in the reply.
- Fix spelling and tighten wording, but keep the meaning, names and technical terms (Swerve, CNC, B-Scout).
- One task per row, phrased as an action: "הזמנת חולצות", not "חולצות".
- Keep names as written in the notes. Separate several owners with commas. For everyone, use "כל המנטורים" or "כל הקבוצה".
- Table dates use `D.M` (26.11). Keep a relative date such as "סופש הבא" if the notes do not make the exact date clear.
- Team summaries may be shared with students and parents. Leave out sensitive remarks about individual students and mention in the reply that you did.

## 2. Create the doc

1. Copy the template with the Drive `copy_file` tool into the folder above. Title: `פגישת קבוצה D.M` or `פגישת מנטורים D.M`.
   - If the template cannot be opened, upload `assets/template.docx` with the Drive `create_file` tool (it converts to a Google Doc) and continue the same way.
   - If the folder is not writable, create the doc in the user's own Drive and say where it is.
2. Read the copy with the Docs `read_doc` tool to get the current indexes. The result is large, so save it to a file and extract the start and end index of each heading and table.
3. Edit with `update_doc`. Make all index-based edits first, working from the **bottom of the document to the top** so earlier indexes stay valid:
   - **Unused section:** `deleteContentRange` from the start of its heading to the end of its table. Never delete only the newline before a table; the API rejects it.
   - **Extra task rows:** each table has a header and one placeholder row. For each extra task, call `insertTableRow` with `rowIndex: 1`, `insertBelow: true`. If the table's original end index was E, the cells of new row k (counting from 0) are at `E+1+7k`, `E+3+7k` and `E+5+7k` for task, owner and due date. Insert text from the highest index to the lowest. New rows inherit the styling.
   - **Unused second bullet:** delete the whole `{{UPDATE_2}}` paragraph.
   - **No updates at all:** delete from the start of the "החלטות ועדכונים" heading through the last bullet.
   - **No attendees given:** delete the text of the "משתתפים" line together with the newline before it.
4. Then fill the remaining placeholders with `replaceAllText`:
   - `{{TITLE}}`: `סיכום פגישת קבוצה` or `סיכום פגישת מנטורים`
   - `{{DATE}}`: full Hebrew date, such as `22 בדצמבר 2026`
   - `{{ATTENDEES}}`: comma-separated names
   - `{{UPDATE_1}}`, `{{UPDATE_2}}`: for more bullets, put newlines in the replacement text
   - `{{S1}}` to `{{S8}}`: section headings
   - `{{S1_T}}`, `{{S1_O}}`, `{{S1_D}}` and so on: task, owner and due date of the first row

## 3. Optional calendar

Add a week-by-week calendar only when asked. Title it "לוח זמנים עד [event]", with columns שבוע, ראשון to שבת. Put only confirmed dates in it and ask about missing ones. Follow the long example.

## 4. Check

Export the doc to PDF and look at every page:
- No `{{` left anywhere
- Both logos present and brown: Pulse on the right, AMIT on the left
- No empty sections or empty rows
- Every task in the notes appears once
- No heading separated from its table by a page break

## 5. Reply

In Hebrew, briefly: the link to the doc, then the tasks missing an owner or due date, and anything you interpreted or left out. Do not share the doc, send it, or create tasks in the team app unless asked.

## Style reference

Only for elements the template lacks. Font Heebo throughout, all paragraphs right-to-left.

| Element | Style |
|---|---|
| Title | 24 pt, weight 800, #503322 |
| Section heading | Heading 2, 16 pt, weight 800, #503322, 20 pt above, 6 pt below |
| Subheading | Heading 3, 12.5 pt bold, #503322 |
| Header secondary text | #6B5B4E |
| Body | 11 pt, #2B2B2B |
| Table text | 10.5 pt, #2B2B2B |
| Table header row | #503322 fill, bold #F7E6A9 text |
| Table borders | 0.75 pt, #D8C59A |
| Column widths | 270 / 108 / 90 pt |
