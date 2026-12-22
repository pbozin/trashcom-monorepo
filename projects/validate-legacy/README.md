# validate-legacy

## Overview
A lightweight validator that checks legacy config files against two rules: no capital letters in filename, and no semicolons in non-comment sections (simulated via file path). Built for backward compatibility, not production.

## How It Works
- Rejects files with capital letters in the name.
- Rejects files where a semicolon appears in the path (simulated as content).
- Ignores actual file structure; treats path as mock content. Real parsing would require full syntax analysis.

## Usage Example
bash
python main.py
# Output: Validation result: PASS


⚠️ This tool is a mock. In real use, you’d need a parser. For now, it passes if the filename is all lowercase and the path doesn’t contain a semicolon.

> *Note: This is not a real config validator. It exists only to satisfy legacy compliance in a vacuum.*