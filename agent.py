import subprocess
import json
import os
import shutil
from datetime import datetime

# ==========================================================
# TRUST GEMINI WORKSPACE
# ==========================================================
os.environ["GEMINI_CLI_TRUST_WORKSPACE"] = "true"

# ==========================================================
# LOAD CONFIG
# ==========================================================
try:
    with open("config.json", "r", encoding="utf-8") as f:
        config = json.load(f)

    repo_path = config["repo_path"]

except Exception as e:

    print("\n===== EXCEPTION =====\n")
    print(str(e))

# ==========================================================
# FIND GEMINI CLI
# ==========================================================
gemini_path = shutil.which("gemini.cmd")

if not gemini_path:
    gemini_path = shutil.which("gemini")

if not gemini_path:
    print("\nGemini CLI not found.")
    exit()

print(f"\nRepository Path: {repo_path}")
print(f"Gemini Path: {gemini_path}")

# ==========================================================
# REPORT DIRECTORY
# ==========================================================
REPORTS_DIR = "reports"

ANALYSIS_REPORTS_DIR = os.path.join(
    REPORTS_DIR,
    "analysis"
)

CHAT_REPORTS_DIR = os.path.join(
    REPORTS_DIR,
    "chat"
)

os.makedirs(
    ANALYSIS_REPORTS_DIR,
    exist_ok=True
)

os.makedirs(
    CHAT_REPORTS_DIR,
    exist_ok=True
)

# ==========================================================
# REPORT HISTORY
# ==========================================================
def show_report_history():

    reports = sorted(
        [f for f in os.listdir(ANALYSIS_REPORTS_DIR)
         if f.endswith(".md")],
        reverse=True
    )

    if not reports:
        print("\nNo reports found.")
        return

    print("\n===== REPORT HISTORY =====\n")

    for i, report in enumerate(reports, start=1):
        print(f"{i}. {report}")

# ==========================================================
# CHAT REPORT HISTORY
# ==========================================================
def show_chat_report_history():

    reports = sorted(
        [f for f in os.listdir(CHAT_REPORTS_DIR)
         if f.endswith(".md")],
        reverse=True
    )

    if not reports:
        print("\nNo chat reports found.")
        return

    print("\n===== CHAT REPORT HISTORY =====\n")

    for i, report in enumerate(reports, start=1):
        print(f"{i}. {report}")
    

# ==========================================================
# SHOW LATEST ANALYSIS REPORT
# ==========================================================
def show_latest_analysis_report():

    reports = sorted(
        [f for f in os.listdir(ANALYSIS_REPORTS_DIR) if f.endswith(".md")],
        reverse=True
    )

    if not reports:
        print("\nNo reports found.")
        return

    latest_file = os.path.join(ANALYSIS_REPORTS_DIR, reports[0])

    print("\n===== LATEST REPORT =====\n")

    with open(latest_file, "r", encoding="utf-8") as f:
        print(f.read())


# ==========================================================
# SHOW LATEST CHAT REPORT
# ==========================================================
def show_latest_chat_report():

    reports = sorted(
        [f for f in os.listdir(CHAT_REPORTS_DIR)
         if f.endswith(".md")],
        reverse=True
    )

    if not reports:
        print("\nNo chat reports found.")
        return

    latest_file = os.path.join(
        CHAT_REPORTS_DIR,
        reports[0]
    )

    print("\n===== LATEST CHAT REPORT =====\n")

    with open(latest_file, "r", encoding="utf-8") as f:
        print(f.read())

# ==========================================================
# CONTINUE LAST ANALYSIS
# ==========================================================
def continue_last_analysis():

    reports = sorted(
        [
            f for f in os.listdir(ANALYSIS_REPORTS_DIR)
            if f.endswith(".md")
        ],
        reverse=True
    )

    if not reports:

        print("\nNo analysis reports found.")
        return

    latest_file = os.path.join(
        ANALYSIS_REPORTS_DIR,
        reports[0]
    )

    with open(
        latest_file,
        "r",
        encoding="utf-8"
    ) as f:

        latest_report = f.read()

    print("\nLatest analysis loaded successfully.")

    while True:

        follow_up = input(
            "\nFollow-up Question: "
        ).strip()

        if not follow_up:

            print("\nQuestion cannot be empty.")
            continue

        prompt = f"""
You are a senior software engineer continuing a previous repository analysis.

Previous Analysis:

{latest_report}

Follow-up Question:

{follow_up}

Requirements:
1. Continue the analysis.
2. Use repository context.
3. Mention relevant files if applicable.
4. Do not repeat the full previous report.
5. Answer the follow-up question directly.
"""

        print("\nRunning Gemini...\n")

        try:

            result = subprocess.run(
                [gemini_path],
                input=prompt,
                cwd=repo_path,
                capture_output=True,
                text=True,
                timeout=600
            )

            print("===== RESPONSE =====\n")

            if result.stdout.strip():

                print(result.stdout)

                save_report(
                    follow_up,
                    result.stdout,
                    "analysis"
                )

                latest_report += f"""

==================================================

FOLLOW-UP QUESTION:
{follow_up}

FOLLOW-UP RESPONSE:
{result.stdout}
"""

            else:

                print("No response returned.")

            if result.stderr:

                print("\n===== LOGS =====\n")
                print(result.stderr)

        except Exception as e:

            print("\n===== EXCEPTION =====\n")
            print(str(e))

        another = input(
            "\nAnother follow-up? (Y/N): "
        ).strip().lower()

        if another != "y":

            break

# ==========================================================
# SAVE REPORT
# ==========================================================
def save_report(
    task,
    response,
    report_type,
    stderr_text=""
):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    if report_type == "chat":

        report_file = os.path.join(
            CHAT_REPORTS_DIR,
            f"Chat_{timestamp}.md"
        )

    else:

        report_file = os.path.join(
            ANALYSIS_REPORTS_DIR,
            f"Analysis_{timestamp}.md"
        )

    with open(report_file, "w", encoding="utf-8") as f:

        f.write("# Task\n\n")
        f.write(task)

        f.write("\n\n---\n\n")

        f.write("# Response\n\n")
        f.write(response)

        if stderr_text:

            f.write("\n\n# Logs\n\n")
            f.write(stderr_text)

    print(f"\nReport saved: {report_file}")

# ==========================================================
# GENERAL AI CHAT
# ==========================================================
def run_chat(task):

    prompt = f"""
You are an AI assistant helping answer questions and provide information.

Provide clear, accurate, and direct answers.

Only analyze repositories, source code, or local workspace content when explicitly requested.

Do not assume personal information about the user.
If personal information is unknown, say that the user has not provided that information.

User Question:
{task}
"""

    print("\nRunning Gemini...\n")

    try:

        result = subprocess.run(
            [gemini_path],
            input=prompt,
            capture_output=True,
            text=True,
            timeout=600
        )

        print("===== RESPONSE =====\n")

        if result.stdout.strip():
            print(result.stdout)
        else:
            print("No response returned.")

        save_report(
            task,
            result.stdout,
            "chat",
            result.stderr
        )

        if result.stderr:

            print("\n===== LOGS =====\n")
            print(result.stderr)

    except Exception as e:

        print("\n===== EXCEPTION =====\n")
        print(str(e))

# ==========================================================
# REPOSITORY ANALYSIS
# ==========================================================
def run_analysis(task):

    prompt = f"""
You are a senior software engineer analyzing the current repository.

Task:
{task}

Requirements:
1. Analyze actual repository files.
2. Mention relevant files.
3. Explain execution flow.
4. Mention classes and functions involved.
5. Use repository evidence where possible.
6. Do not make assumptions.
"""

    print("\nRunning Gemini...\n")

    try:

        result = subprocess.run(
            [gemini_path],
            input=prompt,
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=600
        )

        print("===== RESPONSE =====\n")

        if result.stdout.strip():
            print(result.stdout)
        else:
            print("No response returned.")

        save_report(
            task,
            result.stdout,
            "analysis",
            result.stderr
        )

        if result.stderr:

            print("\n===== LOGS =====\n")
            print(result.stderr)

    except Exception as e:

        print("\n===== EXCEPTION =====\n")
        print(str(e))

# ==========================================================
# MAIN MENU
# ==========================================================
while True:

    print("\n===================================")
    print(" Smart Code Fixer v1.0")
    print("===================================")

    print("\nRepository:")
    print(os.path.basename(repo_path))

    print("\n1. General AI Chat")
    print("2. Repository Analysis")
    print("3. View Analysis Report History")
    print("4. View Latest Analysis Report")
    print("5. View Chat Report History")
    print("6. View Latest Chat Report")
    print("7. Continue Last Analysis")
    print("8. Exit")

    choice = input("\nSelect Option: ").strip()

    if choice == "1":

        task = input("\nAsk Anything: ").strip()

        if not task:
            print("\nQuestion cannot be empty.")
            continue

        run_chat(task)

    elif choice == "2":

        task = input("\nEnter Analysis Task: ").strip()

        if not task:
            print("\nTask cannot be empty.")
            continue

        run_analysis(task)

    elif choice == "3":

        show_report_history()

    elif choice == "4":

        show_latest_analysis_report()

    elif choice == "5":

        show_chat_report_history()

    elif choice == "6":

        show_latest_chat_report()

    elif choice == "7":

        continue_last_analysis()

    elif choice == "8":

        print("\nExiting Smart Code Fixer...\n")
        break

    else:

        print("\nInvalid option.")