# Pulse 11905 skills

A private Claude plugin marketplace for the mentors of FRC Team 11905 Pulse.

| Plugin | What it does |
|---|---|
| `pulse-meeting-summary` | Turns rough meeting notes into a branded Hebrew Google Doc. Needs the Google Drive and Google Docs connectors. |
| `pulse-presentations` | Converts a `.pptx` deck into the Pulse design. |

## Install

You need read access to this repository on GitHub.

**Claude (web or desktop):** Customize > Plugins > Add > Add marketplace > Add from a repository, then enter `Pulse-11905/pulse-skills` and add the plugins you want.

**Claude Code:**

```
/plugin marketplace add Pulse-11905/pulse-skills
/plugin install pulse-meeting-summary@pulse-11905
/plugin install pulse-presentations@pulse-11905
```

## Add a skill

1. Create this structure. Use the same lowercase, hyphenated name throughout:

   ```
   plugins/my-skill/
     .claude-plugin/plugin.json
     skills/my-skill/SKILL.md
   ```

   A `.skill` file is a zip. Unzip it and put its folder under `skills/`.
2. Copy `plugin.json` from another plugin and change `name`, `description` and `author`.
3. Add an entry to `plugins` in `.claude-plugin/marketplace.json`.
4. Run `claude plugin validate .`
5. Open a pull request.

When you change an existing skill, raise `version` in its `plugin.json`. Otherwise installed copies do not update.

## Rules

- No passwords, API keys, or personal details of students or parents.
- Review skills from outside the team before adding them, scripts included.
