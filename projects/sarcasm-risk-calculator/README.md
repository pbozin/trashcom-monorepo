# sarcasm-risk-calculator

A tool that detects when your code comments are too verbose or absurd — and responds with escalating levels of sarcasm.

## Overview

`sarcasm-risk-calculator` analyzes code comments for verbose or absurd phrasing and returns a severity level with a witty, escalating sarcastic message. It's designed to catch over-the-top comments before they become official memes.

## How It Works

The tool checks for verbose modifiers (like 'very', 'extremely') and absurd terms (like 'cosmic', 'infinite'). If either is found, it assigns a severity level: trivial, severe, or apocalyptic. Apocalyptic triggers a physics-level joke, while severe flags over-exaggeration.

## Usage Example

python
severity, message = analyze_sarcasm_risk("incredibly complex algorithm")
print(f"Risk: {severity} - {message}")
# Output: Risk: severe - This is over the top. I'm not even sure if you're serious.


Use it to keep your code comments grounded — or at least not rewriting the laws of physics.