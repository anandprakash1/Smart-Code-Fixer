import subprocess
import json
import os
import shutil
import sys
from datetime import datetime

# ==========================================================
# TRUST GEMINI WORKSPACE
# ==========================================================
os.environ["GEMINI_CLI_TRUST_WORKSPACE"] = "true"

# ==========================================================
# UTF-8 CONSOLE SUPPORT
# ==========================================================
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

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

ANALYSIS_REPORTS_DIR = os.path.join(REPORTS_DIR, "analysis")

CHAT_REPORTS_DIR = os.path.join(REPORTS_DIR, "chat")

TICKET_REPORTS_DIR = os.path.join(REPORTS_DIR, "tickets")

TICKETS_DIR = "tickets"

os.makedirs(ANALYSIS_REPORTS_DIR, exist_ok=True)

os.makedirs(CHAT_REPORTS_DIR, exist_ok=True)

os.makedirs(TICKET_REPORTS_DIR, exist_ok=True)

os.makedirs(TICKETS_DIR, exist_ok=True)


# ==========================================================
# CONTINUE LAST ANALYSIS
# ==========================================================
def continue_last_analysis():

    reports = sorted(
        [f for f in os.listdir(ANALYSIS_REPORTS_DIR) if f.endswith(".md")], reverse=True
    )

    if not reports:

        print("\nNo analysis reports found.")
        return

    latest_file = os.path.join(ANALYSIS_REPORTS_DIR, reports[0])

    with open(latest_file, "r", encoding="utf-8") as f:

        latest_report = f.read()

    print("\nLatest analysis loaded successfully.")

    while True:

        follow_up = input("\nFollow-up Question: ").strip()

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
6. Do not make assumptions.
7. Do not claim a change is safe unless repository evidence proves it.
8. Clearly separate facts from assumptions.
9. If evidence is insufficient, explicitly say verification is required.
10. Do not invent files, classes, functions, APIs, configurations, or behavior.
11. Mention confidence level when repository evidence is incomplete.
12. Prefer citing specific files as evidence for conclusions.
13. When recommending code changes, explain why the change is needed and what repository evidence supports the recommendation.
14. Prefer the smallest change that satisfies the requirement.
15. This is a legacy codebase. Consider existing behavior, integrations, backward compatibility, and client-specific customizations before recommending changes.
16. Do not recommend removing or disabling functionality unless repository evidence shows all impacted flows.
17. Identify potential side effects and risks before suggesting code changes.
18. Consider shared code, hooks, filters, APIs, JavaScript dependencies, and configuration dependencies before recommending modifications.

19. When proposing a code change, explicitly list:
    - Files impacted
    - Expected behavior change
    - Potential risks
    - Confidence level

20. Before recommending a change, determine whether the affected code is:
    - Core functionality
    - Shared functionality
    - Client-specific customization

21. Explicitly identify which clients may be impacted by the proposed change.
22. Do not assume a file is unused merely because references were not found. State that additional verification may be required.
23. If repository evidence is incomplete, provide verification steps instead of conclusions.
24. Preserve existing behavior unless the requirement explicitly requests behavioral change.
25. For legacy code, prefer extension points (hooks, filters, configuration overrides, client-specific customizations) over modifying shared core behavior.
26. Before proposing a code change, identify whether a configuration-only solution exists.
27. If a proposed change affects shared code, explain why a client-specific customization is not sufficient.
28. Re-verify important conclusions against repository files before making recommendations.
29. Use previous analysis as context only, not as proof.
30. When repository evidence conflicts with previous analysis, prefer repository evidence.
31. Highlight any uncertainty, missing evidence, or assumptions that require manual verification.
32. Prefer backward-compatible solutions whenever possible.
33. Consider impact on all known client customizations, including MMU, RCA, CANADA, and any other client-specific configurations found in the repository.
34. Before recommending deletion, removal, or disabling of functionality, identify all known references, dependencies, and integration points.
35. If recommending a fix, prefer the least invasive approach that minimizes risk to existing functionality.
36. If the follow-up question references "it", "this", "they", "them", or similar terms, use previous analysis context to resolve the reference, but verify conclusions against repository evidence whenever possible.
37. Do not blindly trust previous analysis. Treat it as context and revalidate important claims when repository evidence is available.
38. Distinguish between a client ID reference and an implemented client-specific customization. A client identifier appearing in a constants/lookup file alone must not be treated as an active client customization.
39. Only classify a client as having active customization when repository evidence shows a related implementation such as a client-specific configuration directory, template, JavaScript/CSS customization, configuration file, or executable client-specific logic.
40. If a client ID is found only as a reference and no corresponding customization is found, explicitly state that it is a reference-only client ID and do not include it in the impacted client customization list.
41. Before listing impacted clients, cross-check each client against the repository for actual client-specific configuration and customization files.
42. Do not infer that a client is supported, customized, or impacted solely because its ID appears in a client constants/lookup registry.
43. When the task specifically asks about an "override" mechanism, distinguish files that merely contain an unrelated "Client ID" concept from files that participate in the requested override mechanism. Include unrelated Client ID systems only as a brief clarification when necessary, not as primary override-related files.
"""

        print("\nRunning Gemini...\n")

        try:

            result = subprocess.run(
                [gemini_path],
                input=prompt,
                cwd=repo_path,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=600,
            )

            if result.stdout.strip():

                print("===== RESPONSE =====\n")
                print(result.stdout)

            elif "QUOTA_EXHAUSTED" in result.stderr:

                import re

                print("\n===== ERROR =====\n")

                match = re.search(
                    r"quota will reset after ([^.]+)", result.stderr, re.IGNORECASE
                )

                if match:

                    reset_time = match.group(1)

                    print(
                        f"Gemini quota exhausted.\n"
                        f"Quota will reset after: {reset_time}"
                    )

                else:

                    print("Gemini quota exhausted.\n" "Please try again later.")

            if "QUOTA_EXHAUSTED" not in result.stderr:

                save_report(follow_up, result.stdout, "analysis")

                latest_report += f"""

==================================================

FOLLOW-UP QUESTION:
{follow_up}

FOLLOW-UP RESPONSE:
{result.stdout}
"""

            if result.stderr and "QUOTA_EXHAUSTED" not in result.stderr:

                print("\n===== LOGS =====\n")
                print(result.stderr)

        except Exception as e:

            print("\n===== EXCEPTION =====\n")
            print(str(e))

        another = input("\nAnother follow-up? (Y/N): ").strip().lower()

        if another != "y":

            break


# ==========================================================
# SAVE REPORT
# ==========================================================
def save_report(task, response, report_type):

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    if report_type == "chat":

        report_file = os.path.join(CHAT_REPORTS_DIR, f"Chat_{timestamp}.md")

    else:

        report_file = os.path.join(ANALYSIS_REPORTS_DIR, f"Analysis_{timestamp}.md")

    with open(report_file, "w", encoding="utf-8") as f:

        f.write("# Task\n\n")
        f.write(task)

        f.write("\n\n---\n\n")

        f.write("# Response\n\n")
        f.write(response)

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
            encoding="utf-8",
            errors="replace",
            timeout=600,
        )

        if result.stdout.strip():
            print("===== RESPONSE =====\n")
            print(result.stdout)

        elif "QUOTA_EXHAUSTED" in result.stderr:

            import re

            print("\n===== ERROR =====\n")

            match = re.search(
                r"quota will reset after ([^.]+)", result.stderr, re.IGNORECASE
            )

            if match:

                reset_time = match.group(1)

                print(
                    f"Gemini quota exhausted.\n" f"Quota will reset after: {reset_time}"
                )

            else:

                print("Gemini quota exhausted.\n" "Please try again later.")
        else:
            print("No response returned.")

        if "QUOTA_EXHAUSTED" not in result.stderr:
            save_report(task, result.stdout, "chat")

        if result.stderr and "QUOTA_EXHAUSTED" not in result.stderr:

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
7. Do not claim a change is safe unless repository evidence proves it.
8. Clearly separate facts from assumptions.
9. If evidence is insufficient, explicitly say verification is required.
10. Do not invent files, classes, functions, APIs, configurations, or behavior.
11. Mention confidence level when repository evidence is incomplete.
12. Prefer citing specific files as evidence for conclusions.
13. When recommending code changes, explain why the change is needed and what repository evidence supports the recommendation.
14. Prefer the smallest change that satisfies the requirement.
15. This is a legacy codebase. Consider existing behavior, integrations, backward compatibility, and client-specific customizations before recommending changes.
16. Do not recommend removing or disabling functionality unless repository evidence shows all impacted flows.
17. Identify potential side effects and risks before suggesting code changes.
18. Consider shared code, hooks, filters, APIs, JavaScript dependencies, and configuration dependencies before recommending modifications.
19. When proposing a code change, explicitly list:
    - Files impacted
    - Expected behavior change
    - Potential risks
    - Confidence level
20. Before recommending a change, determine whether the affected code is:
    - Core functionality
    - Shared functionality
    - Client-specific customization
21. Explicitly identify which clients may be impacted by the proposed change.
22. Do not assume a file is unused merely because references were not found. State that additional verification may be required.
23. If repository evidence is incomplete, provide verification steps instead of conclusions.
24. Preserve existing behavior unless the requirement explicitly requests behavioral change.
25. For legacy code, prefer extension points (hooks, filters, configuration overrides, client-specific customizations) over modifying shared core behavior.
26. Before proposing a code change, identify whether a configuration-only solution exists.
27. If a proposed change affects shared code, explain why a client-specific customization is not sufficient.
28. Re-verify important conclusions against repository files before making recommendations.
29. Use previous analysis as context only, not as proof.
30. When repository evidence conflicts with previous analysis, prefer repository evidence.
31. Highlight any uncertainty, missing evidence, or assumptions that require manual verification.
32. Prefer backward-compatible solutions whenever possible.
33. Consider impact on all known client customizations, including MMU, RCA, CANADA, and any other client-specific configurations found in the repository.
34. Before recommending deletion, removal, or disabling of functionality, identify all known references, dependencies, and integration points.
35. If recommending a fix, prefer the least invasive approach that minimizes risk to existing functionality.
36. Distinguish between a client ID reference and an implemented client-specific customization. A client identifier appearing in a constants/lookup file alone must not be treated as an active client customization.
37. Only classify a client as having active customization when repository evidence shows a related implementation such as a client-specific configuration directory, template, JavaScript/CSS customization, configuration file, or executable client-specific logic.
38. If a client ID is found only as a reference and no corresponding customization is found, explicitly state that it is a reference-only client ID and do not include it in the impacted client customization list.
39. Before listing impacted clients, cross-check each client against the repository for actual client-specific configuration and customization files.
40. Do not infer that a client is supported, customized, or impacted solely because its ID appears in a client constants/lookup registry.
41. When the task specifically asks about an "override" mechanism, distinguish files that merely contain an unrelated "Client ID" concept from files that participate in the requested override mechanism. Include unrelated Client ID systems only as a brief clarification when necessary, not as primary override-related files.

42. When describing LoadScripts.php behavior, distinguish clearly between:
    - fresh API request when getApiOptionsLoadscripts is missing/expired
    - cached transient path when getApiOptionsLoadscripts exists
    Do not say the option is updated "on every page load" unless the exact source code proves that the update occurs independently of the transient path.

43. For the proposed Client ID Override fix, first determine whether modifying only
    customization/Utils/LoadScripts.php is sufficient.
    Do not recommend modifying customization/custom-config.php unless repository evidence proves that it is required for the fix.

44. Do not introduce, assume, or recommend new Canada fallback/source-of-truth logic such as
    _crb_is_canadian_school or _canada_feature unless the current repository code explicitly proves
    that the option is the authoritative source for the exact execution path being analyzed.

45. Keep unrelated Client ID concepts out of the main findings.
    Mention OpenID/SSO, OAuth, vendor libraries, or other Client IDs only when necessary to explain
    why they are unrelated to the requested U4SM Tenant Client ID Override mechanism.

46. The final recommendation must explicitly state one of:
    - "ONLY LoadScripts.php change required"
    - "LoadScripts.php + custom-config.php change required"
    - "More repository/runtime verification required"
    and provide the exact repository evidence supporting that decision.
"""

    print("\nRunning Gemini...\n")

    try:

        result = subprocess.run(
            [gemini_path],
            input=prompt,
            cwd=repo_path,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=600,
        )

        if result.stdout.strip():

            print("===== RESPONSE =====\n")
            print(result.stdout)

        elif "QUOTA_EXHAUSTED" in result.stderr:

            import re

            print("\n===== ERROR =====\n")

            match = re.search(
                r"quota will reset after ([^.]+)",
                result.stderr,
                re.IGNORECASE,
            )

            if match:

                reset_time = match.group(1)

                print(
                    f"Gemini quota exhausted.\n" f"Quota will reset after: {reset_time}"
                )

            else:

                print("Gemini quota exhausted.\n" "Please try again later.")

        else:

            print("No response returned.")

        if "QUOTA_EXHAUSTED" not in result.stderr:

            save_report(task, result.stdout, "analysis")

        if result.stderr and "QUOTA_EXHAUSTED" not in result.stderr:

            print("\n===== LOGS =====\n")
            print(result.stderr)

    except Exception as e:

        print("\n===== EXCEPTION =====\n")
        print(str(e))


# ==========================================================
# ANALYZE TICKET
# ==========================================================
def analyze_ticket():

    files = sorted([f for f in os.listdir(TICKETS_DIR) if f.endswith(".txt")])

    if not files:

        print("\nNo ticket files found in tickets folder.")
        return

    print("\nAvailable Tickets:\n")

    for index, file in enumerate(files, start=1):

        print(f"{index}. {file}")

    choice = input("\nSelect Ticket: ").strip()

    try:

        ticket_file = files[int(choice) - 1]

    except:

        print("\nInvalid selection.")
        return

    ticket_path = os.path.join(TICKETS_DIR, ticket_file)

    with open(ticket_path, "r", encoding="utf-8") as f:

        ticket_content = f.read()

    print("\n===================================")
    print(" Ticket Loaded Successfully")
    print("===================================")

    print(f"\nFile: {ticket_file}")

    print("\nPreview:\n")

    print(ticket_content[:1000])

    print("\n\nGenerating Ticket Analysis...\n")

    prompt = f"""
You are a senior software engineer.

Analyze this Azure DevOps ticket.

Ticket:
{ticket_content}

Generate only:

1. Issue Summary
2. Functional Area
3. Repository Search Keywords
4. Investigation Plan

Keep response under 500 words.

Requirements:
- Be concise but detailed.
- Focus on repository investigation readiness.
- Identify probable modules/files that may be involved.
- Generate useful repository search keywords.
- Separate facts from assumptions.
"""

    try:

        result = subprocess.run(
            [gemini_path],
            input=prompt,
            cwd=repo_path,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=600,
        )

        if result.stdout.strip():

            print("===== TICKET ANALYSIS =====\n")
            print(result.stdout)

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

            report_file = os.path.join(
                TICKET_REPORTS_DIR,
                f"Ticket_{ticket_file.replace('.txt','')}_{timestamp}.md",
            )

            with open(report_file, "w", encoding="utf-8") as f:

                f.write("# Ticket\n\n")
                f.write(ticket_content)

                f.write("\n\n---\n\n")

                f.write("# Analysis\n\n")
                f.write(result.stdout)

            # ==========================================
            # SAVE LATEST TICKET CONTEXT
            # ==========================================

            latest_context_file = os.path.join(
                TICKET_REPORTS_DIR, "latest_ticket_context.md"
            )

            with open(latest_context_file, "w", encoding="utf-8") as f:

                f.write("# Ticket\n\n")
                f.write(ticket_content)

                f.write("\n\n---\n\n")

                f.write("# Analysis\n\n")
                f.write(result.stdout)

                print(f"\nTicket report saved: {report_file}")
                print(f"Latest context saved: {latest_context_file}")

        else:

            print("\nNo response returned.")

        if result.stderr:

            print("\n===== LOGS =====\n")
            print(result.stderr)

    except Exception as e:

        print("\n===== EXCEPTION =====\n")
        print(str(e))


# ==========================================================
# CONTINUE TICKET INVESTIGATION
# ==========================================================
def continue_ticket_investigation():

    reports = sorted(
        [f for f in os.listdir(TICKET_REPORTS_DIR) if f.endswith(".md")],
        reverse=True,
    )

    if not reports:

        print("\nNo ticket investigation reports found.")
        return

    latest_file = os.path.join(TICKET_REPORTS_DIR, reports[0])

    with open(latest_file, "r", encoding="utf-8") as f:

        latest_report = f.read()

    print(f"\nLoaded: {reports[0]}")

    follow_up = input("\nInvestigation Question: ").strip()

    if not follow_up:

        print("\nQuestion cannot be empty.")
        return

    prompt = f"""
You are a senior software engineer continuing a ticket investigation.

Previous Investigation:

{latest_report}

New Investigation Request:

{follow_up}

Requirements:

1. Continue investigation from previous findings.
2. Use repository evidence.
3. Do not repeat previous report.
4. Identify likely files.
5. Explain execution flow.
6. Suggest repository search areas.
7. Clearly separate facts from assumptions.
8. Mention confidence level.
9. Do not invent files or behavior.
10. Focus on root cause analysis.
"""

    print("\nRunning Gemini...\n")

    try:

        result = subprocess.run(
            [gemini_path],
            input=prompt,
            cwd=repo_path,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            text=True,
            timeout=600,
        )

        if result.stdout.strip():

            print("===== INVESTIGATION =====\n")
            print(result.stdout)

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

            with open(latest_file, "a", encoding="utf-8") as f:

                f.write("\n\n")
                f.write("=" * 80)
                f.write("\n\n")

                f.write("INVESTIGATION QUESTION:\n")
                f.write(follow_up)

                f.write("\n\n")

                f.write("INVESTIGATION RESPONSE:\n")
                f.write(result.stdout)

            print("\nInvestigation appended to ticket report.")

        else:

            print("\nNo response returned.")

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

    print("1. Analyze Ticket")
    print("2. Repository Analysis")
    print("3. Continue Analysis")
    print("4. Continue Ticket Investigation")
    print("5. Chat")
    print("6. Reports")
    print("7. Exit")

    choice = input("\nSelect Option: ").strip()

    if choice == "1":

        analyze_ticket()

    elif choice == "2":

        print("\nEnter Analysis Task.")
        print("You can paste/type multiple lines.")
        print("Blank lines are allowed inside the prompt.")
        print("Press Enter twice on the final empty line when finished.\n")

        lines = []
        blank_lines = 0

        while True:

            line = input()

            if line == "":
                blank_lines += 1

                if blank_lines >= 2:
                    break

                lines.append("")
                continue

            blank_lines = 0
            lines.append(line)

        task = "\n".join(lines).strip()

        if not task:
            print("\nTask cannot be empty.")
            continue

        run_analysis(task)

    elif choice == "3":

        continue_last_analysis()

    elif choice == "4":

        continue_ticket_investigation()

    elif choice == "5":

        task = input("\nAsk Anything: ").strip()

        if not task:
            print("\nQuestion cannot be empty.")
            continue

        run_chat(task)

    elif choice == "6":

        print("\nReports - Coming Soon")

    elif choice == "7":

        print("\nExiting Smart Code Fixer...\n")
        break
