# severity-sarcasm-calculator

## Overview
A tool that assigns bureaucratic severity labels to software inputs. It's not actually sarcastic — just *very* corporate.

## How It Works
- Takes a string input.
- Normalizes it to lowercase.
- Maps 'feature' → 'trivial', 'bug' → 'mildly concerning', anything else → 'unknown'.
- Case-insensitive. Even empty strings get a polite 'unknown'.

## Usage Example
bash
$ python main.py
trivial
mildly concerning
unknown


*Note: This tool does not detect sarcasm. It only detects what management would call 'a feature' or 'a bug'.