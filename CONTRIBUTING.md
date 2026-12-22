# Contributing

What helps most is experience from a real plant: a line of the checklist that nobody can answer, a control that did not survive a night shift, or a document that is missing. There is none yet on updates, on incidents or on vendors.

When you write a control:

- Give it the next number in its document, and never use a number twice. Other people's standards point to them.
- Say what to do in words that an operator and an auditor both understand.
- Say what can go wrong in the process, and how to go back.
- Name the standard it follows, with the number of its requirement.
- Leave out names of plants, real addresses and passwords.

When you change a tool, remember that it runs in a plant. It opens one connection at a time, it only reads, and it says before it starts that permission is needed. Run the tests first:

```bash
python3 -m unittest discover -s tests
```

Open an issue before a large change. What you contribute is under the MIT licence.
