# sarcasm-risk-estimator

A tool that detects sarcasm in project descriptions and assigns a severity tier.

## Overview

`sarcasm-risk-estimator` scans project descriptions for linguistic cues like pronouns and auxiliary verbs to identify sarcasm. It uses simple heuristics and frequency analysis to flag high-risk statements, returning a severity tier from 'mildly questionable' to 'catastrophic overreach'.

## How It Works

The tool extracts pronouns (e.g., 'I', 'we', 'they') and auxiliary verbs (e.g., 'can', 'will') from text. It then applies a simplified FFT to simulate temporal dynamics, and checks for spikes in pronoun usage or auxiliary patterns. If both a high-amplitude pattern and a pronoun spike exist — or if it detects phrases like 'just kidding' or 'absolutely ridiculous' — it flags the result as 'catastrophic overreach'.

## Usage Example

python
result = analyze_sarcasm("I’m fine, just kidding")
# Returns: "catastrophic overreach"


Use this to catch sarcasm before it spirals into team chaos. Always review output — even if it says 'mildly questionable', someone might still be pretending to be fine.