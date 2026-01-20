#### Trac ticket number
<!-- Replace XXXXX with the corresponding Trello ticket number. -->
<!-- Or delete the line and write "N/A" if this is a trivial PR. -->

Trello: https://trello.com/c/XXXXX

#### Branch description
Provide a concise overview of the issue or rationale behind the proposed changes.

---

## Checklist

### Overview

<!-- Hint: run `uv run pre-commit run --all-files` locally before pushing so CI does not fail. -->

- [ ] I have added or updated all relevant tests
- [ ] I have reached a reasonable level of code coverage
- [ ] I have added or updated all relevant documentation
- [ ] I have attached images for any relevant UI changes

---

### Code Quality
- [ ] Functions/methods are **≤ 15 lines**
  <!-- Band V – Code size, p.125 -->
- [ ] Functions/methods have **≤ 1 level of nesting**
  <!-- Band V – Code nesting, p.125 -->

---

### Code Quality
- [ ] Templates are **fully modularised** (inheritance / partials used consistently)
  <!-- Band IV – Template cleanliness, p.124 -->
- [ ] Presentation is **fully separated from logic** (no inline styling)
  <!-- Band IV – Template structure, p.124 -->

---

### Testing
- [ ] Automated test suite has **impeccable statement and branch coverage**
  <!-- Band IV – Coverage expectation, p.124; required for Band V  -->
- [ ] Tests are **carefully designed to cover input/output partitions**
  <!-- Band V – Testing depth, p.125 -->
- [ ] Tests address a **wide range of potential error causes**
  <!-- Band V – Testing robustness, p.125 -->
- [ ] All tests pass
  <!-- Band IV–V – Testing reliability, p.124–125 -->

---

### Version Control
- [ ] Commit history shows **consistent, disciplined development** throughout
  <!-- Band I prerequisite for all higher bands, p.119–120 -->
- [ ] Commit messages are **clear and informative**
  <!-- Band I – Version control quality, p.120 -->

---

### Documentation & References
- [ ] README.md reflects current behaviour and usage
  <!-- Band II prerequisite for higher bands, p.121 -->
- [ ] All **reused code or AI-generated code** is explicitly referenced in README.md
  <!-- Band III prerequisite for Band V eligibility, p.123 -->

---

### Usability
- [ ] The feature is **exceptionally polished in usability and completeness**
  <!-- Band V – Usability excellence, p.125 -->

---

### UI Consistency
- [ ] UI is **consistent across the entire application** (layout, terminology, controls)
  <!-- Band IV – UI consistency, p.124 -->
- [ ] UI behaviour matches **user expectations** (dates, identifiers, navigation, feedback)
  <!-- Band IV → expected for Band V, p.124–125 -->

---

## Screenshots (if UI changes)

- Before:
- After:
