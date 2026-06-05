# Smart Code Fixer

AI-powered repository analysis and developer assistance tool built using Python and Gemini CLI.

---

## Overview

Smart Code Fixer helps developers understand, investigate, and document large codebases using natural language.

Instead of manually searching through hundreds of files, developers can ask questions about a repository and receive structured answers based on actual repository analysis.

The tool is designed to improve developer productivity by reducing the time spent locating files, tracing execution flows, and understanding legacy code.

---

## Why Smart Code Fixer Exists

Developers often spend significant time understanding existing systems before making changes.

Common challenges include:

* Understanding legacy code
* Tracing execution flow
* Finding related files
* Identifying involved classes and functions
* Investigating bugs
* Understanding unfamiliar repositories

Smart Code Fixer helps reduce this effort by allowing developers to ask questions in natural language and receive structured answers generated from repository analysis.

---

## Features

### General AI Chat

Ask technical or general questions.

Examples:

* What is OAuth?
* Explain dependency injection.
* How do WordPress hooks work?
* What is JWT?

---

### Repository Analysis

Analyze actual repository content.

Capabilities:

* Identify relevant files
* Explain execution flow
* Locate classes and functions
* Investigate feature implementations
* Understand legacy code
* Analyze application workflows

Analysis is based on repository evidence whenever possible.

---

### Report Generation

Every interaction automatically generates a timestamped Markdown report.

Examples:

* Analysis_2026-06-03_13-54-54.md
* Chat_2026-06-03_12-43-11.md

This allows investigations and knowledge to be preserved for future reference.

---

### Report History

Review previously generated reports.

Benefits:

* Preserve investigation history
* Track previous findings
* Avoid repeating analysis

---

### Latest Report Viewer

Quickly access the most recently generated report.

---

## Analysis Principles

Repository analysis follows the following principles:

1. Analyze actual repository files.
2. Mention relevant files.
3. Explain execution flow.
4. Mention classes and functions involved.
5. Use repository evidence where possible.
6. Avoid unsupported assumptions.

---

## High-Level Architecture

```text
Developer
    │
    ▼
Smart Code Fixer
    │
    ▼
Gemini CLI
    │
    ▼
Repository
    │
    ▼
Analysis Result
    │
    ▼
Markdown Report
```

---

## Project Structure

```text
Smart Code Fixer
│
├── agent.py
├── config.json
├── architecture.md
├── .gitignore
│
└── reports
    ├── analysis
    └── chat
```

---

## Configuration

Update `config.json` with the repository path to analyze.

Example:

```json
{
  "repo_path": "C:\\Projects\\MyRepository"
}
```

---

## Running

Launch the application:

```bash
python agent.py
```

---

## Example Repository Questions

* Explain forgot password functionality.
* Find all files involved in login.
* Explain execution flow for DOB validation.
* Identify classes related to admissions.
* Explain PebblePad integration.
* Find functionality related to password reset.
* Explain how a feature works end-to-end.

---

## Example General Questions

* What is OAuth?
* Explain dependency injection.
* What is JWT?
* How does caching work?
* Explain REST APIs.

---

## Current Version

Version: v1.0

Current Capabilities:

* General AI Chat
* Repository Analysis
* Report Generation
* Report History
* Latest Report Viewer

---

## Design Philosophy

Every feature should be:

* Easy to understand
* Easy to maintain
* Easy to extend
* Useful in day-to-day development work

The goal is not to build a complex AI platform.

The goal is to build a practical engineering assistant that helps developers understand and work with large codebases more efficiently.

---

## Status

Status: Stable

Version: v1.0

Built With:

* Python
* Gemini CLI
* Markdown Reports
