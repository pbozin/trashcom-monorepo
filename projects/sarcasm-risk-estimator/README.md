# sarcasm-risk-estimator

A tool that detects sarcasm in project descriptions and assigns a severity tier — from mildly questionable to catastrophic overreach.

## Overview

`sarcasm-risk-estimator` scans project descriptions for linguistic cues like pronouns and auxiliary verbs, then uses frequency analysis to flag sarcastic undertones. It’s built for teams that want to avoid saying 'I’m fine' when they mean 'I’m about to implode'.

## How It Works

The tool extracts pronouns (e.g., 'I', 'we') and auxiliary verbs (e.g., 'can', 'will') from text. It then simulates a frequency transform (FFT) on sentence structure to detect periodicity — a proxy for ironic rhythm. If pronoun spikes or phrases like 'just kidding' appear, it escalates the risk to 'catastrophic overreach'.

## Usage Example

bash
python main.py "I’m fine, just kidding"
# Output: catastrophic overreach

python main.py "This project is great, no issues"
# Output: mildly questionable


Use it before sprint planning. Or just to avoid making promises you can’t keep — with style.