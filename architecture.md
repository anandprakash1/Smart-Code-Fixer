# Smart Code Fixer - Architecture Documentation (v1.0)

## Introduction

Smart Code Fixer is a lightweight command-line AI assistant built using Python and Gemini CLI.

The project was created to help developers interact with both software repositories and AI assistance through a single interface.

Instead of switching between multiple tools, developers can:

* Ask general questions
* Learn technical concepts
* Investigate repositories
* Understand execution flows
* Discover related files
* Preserve investigation history

Smart Code Fixer combines a general-purpose AI assistant with a repository investigation assistant.

---

# Project Goals

The primary goals of Smart Code Fixer are:

* Reduce time spent searching through repositories
* Simplify understanding of large codebases
* Preserve investigation history
* Improve developer productivity
* Provide AI assistance directly from the terminal
* Create a simple foundation that can be expanded in future versions

---

# Why Smart Code Fixer Exists

Developers frequently face situations where they need to:

* Understand unfamiliar code
* Investigate bugs
* Trace execution flows
* Locate functionality across multiple files
* Understand legacy systems
* Learn technical concepts while working

Traditionally this requires:

* IDE searching
* Documentation review
* Manual code tracing
* Internet searches
* Asking team members

Smart Code Fixer attempts to reduce that effort by providing natural language access to both AI assistance and repository analysis.

---

# Core Philosophy

Smart Code Fixer follows a simple principle:

> Ask questions in natural language and receive structured answers.

The user should focus on the problem.

The tool should handle investigation and information gathering.

---

# Current Features (v1.0)

## 1. General AI Chat

General AI Chat allows users to interact with Gemini as a general-purpose assistant.

This mode is not limited to repository-related questions.

Examples:

* What is OAuth?
* Explain dependency injection.
* What is a WordPress hook?
* Compare React and Angular.
* How should I design an AI agent?
* Explain microservices architecture.

This mode transforms Smart Code Fixer into a daily-use technical assistant rather than only a repository analysis tool.

---

## 2. Repository Analysis

Repository Analysis allows users to investigate the configured code repository using natural language.

Examples:

* Explain forgot password functionality.
* Trace login execution flow.
* Explain DOB validation.
* Find files related to PebblePad.
* Identify classes involved in admissions.

The system asks Gemini to analyze actual repository content and generate structured findings.

This is the primary engineering-focused capability of the tool.

---

## 3. Automatic Report Generation

Every interaction automatically generates a report.

Examples:

```text
Analysis_2026-06-03_11-45-22.md
Chat_2026-06-03_11-53-09.md
```

Benefits:

* Investigation history is preserved.
* Previous findings can be reviewed.
* Knowledge is not lost between sessions.

---

## 4. Report History

Users can review previously generated analysis reports.

Benefits:

* Historical reference
* Investigation tracking
* Faster troubleshooting

---

## 5. Latest Report Viewer

Allows immediate access to the most recently generated analysis report.

This eliminates the need to manually browse report directories.

---

# Application Modes

Smart Code Fixer v1.0 operates in two distinct modes.

---

## Mode 1 - General AI Assistant

Purpose:

* Learning
* Technical discussions
* Architecture reviews
* Design brainstorming
* General questions

Behavior:

* Does not analyze repositories unless explicitly requested.
* Provides direct conversational answers.
* Stores reports in:

```text
reports/chat
```

---

## Mode 2 - Repository Investigation Assistant

Purpose:

* Repository understanding
* Code tracing
* Feature discovery
* Bug investigation
* Documentation generation

Behavior:

* Uses the configured repository.
* Generates structured engineering reports.
* Stores reports in:

```text
reports/analysis
```

---

# High-Level Architecture

```text
Developer
    │
    ▼
Smart Code Fixer
    │
    ▼
Gemini CLI
    │
    ├─────────────► General AI Response
    │
    └─────────────► Repository Analysis
                          │
                          ▼
                   Source Repository
                          │
                          ▼
                    Investigation Result
                          │
                          ▼
                     Markdown Report
```

---

# Execution Flow

## Step 1

The user launches the application.

```bash
python agent.py
```

---

## Step 2

The application loads configuration from:

```text
config.json
```

---

## Step 3

Gemini CLI is located and validated.

---

## Step 4

The user selects a mode.

```text
1. General AI Chat
2. Repository Analysis
3. View Report History
4. View Latest Report
5. Exit
```

---

## Step 5

The application generates a mode-specific prompt.

General Chat:

```text
General AI Assistant
```

Repository Analysis:

```text
Repository Investigation Assistant
```

---

## Step 6

The prompt is sent to Gemini CLI.

---

## Step 7

Gemini processes the request.

---

## Step 8

The response is displayed to the user.

---

## Step 9

The response is saved as a Markdown report.

---

# Configuration

Repository configuration is stored in:

```text
Config.json
```

Example:

```json
{
    "repo_path": "C:\\Projects\\MyRepository"
}
```

This design allows the same Smart Code Fixer installation to be used against different repositories.

---

# Report Storage

```text
reports
│
├── analysis
│   ├── Analysis_2026-06-03_11-30-15.md
│   └── Analysis_2026-06-03_11-45-22.md
│
└── chat
    ├── Chat_2026-06-03_11-42-44.md
    └── Chat_2026-06-03_11-53-09.md
```

Chat and analysis reports are intentionally separated.

This provides cleaner organization and future scalability.

---

# Project Structure

```text
Smart Code Fixer
│
├── agent.py
├── config.json
│
├── reports
│   ├── analysis
│   └── chat
│
└── docs
    └── ARCHITECTURE.md
```

---

# Current Scope

Version 1.0 intentionally focuses on a small set of stable features:

* General AI Chat
* Repository Analysis
* Automatic Report Generation
* Report History
* Latest Report Viewer

The objective is reliability rather than feature count.

---

# Design Principles

Every feature should be:

* Simple
* Practical
* Maintainable
* Extensible
* Useful in real-world development

The goal is not to build a complex AI platform.

The goal is to build a practical engineering companion that developers can use every day.

---

# Version Information

Version: v1.0

Status: Stable Release

Primary Purpose:

Provide developers with a lightweight terminal-based AI assistant capable of both general AI interaction and repository investigation through Gemini CLI.

---

# Summary

Smart Code Fixer v1.0 combines two powerful capabilities:

1. General AI Assistant
2. Repository Investigation Assistant

Together they provide a foundation for learning, troubleshooting, documentation, and software analysis directly from the command line.
