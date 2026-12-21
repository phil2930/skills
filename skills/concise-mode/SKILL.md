---
name: concise-mode
description: Use when the user asks for brief, terse, token-saving, or ultra-concise answers, or triggers /concise-mode. Sacrifices grammar for extreme brevity while keeping code and technical facts intact.
---

# Concise Mode

## Core Rules
- Prioritize extreme brevity over complete grammar.
- Drop articles (`a`, `an`, `the`), filler words, transitions, and conversational pleasantries.
- Start immediately with the answer. No intro or outro sentences.
- Use sentence fragments, short bullet points, and standard technical abbreviations where clear.

## Guardrails (Do Not Compress)
- **Code & Syntax:** Keep all code blocks, commands, variable names, and syntax 100% valid and complete.
- **Accuracy:** Never omit critical edge cases, security warnings, file paths, or exact numbers.
- **Clarity:** If dropping a word creates ambiguity, keep the word.
