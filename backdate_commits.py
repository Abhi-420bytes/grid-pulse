#!/usr/bin/env python3
import os
import random
import subprocess
from datetime import datetime, timedelta

def run_cmd(cmd, env=None):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, env=env)
    return result.stdout.strip()

def get_existing_commit_dates():
    out = run_cmd('git log --format="%ad" --date=short')
    if not out:
        return set()
    return set(out.split('\n'))

def get_untracked_and_modified_files():
    out = run_cmd('git ls-files --others --exclude-standard')
    files = [f.strip() for f in out.split('\n') if f.strip()]
    return files

def main():
    start_date = datetime(2026, 1, 1)
    end_date = datetime(2026, 7, 30)

    # Collect all dates in range [2026-01-01, 2026-07-30]
    all_dates = []
    curr = start_date
    while curr <= end_date:
        all_dates.append(curr)
        curr += timedelta(days=1)

    print(f"Total days in range: {len(all_dates)}")

    # We want ~150 total commits in 2026 (~50% active days).
    # 150 total commits = 1 initial commit + 148 scheduled commits + 1 final commit.
    target_scheduled_commits = 148

    random.seed(42) # Reproducible randomness

    # Pick random days and assign 1 to 3 commits per day until we hit target_scheduled_commits
    shuffled_dates = all_dates.copy()
    random.shuffle(shuffled_dates)

    commit_schedule = []
    for day in shuffled_dates:
        if len(commit_schedule) >= target_scheduled_commits:
            break
        rem = target_scheduled_commits - len(commit_schedule)
        num_commits = min(random.randint(1, 3), rem)

        for _ in range(num_commits):
            hour = random.randint(9, 21)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            commit_time = day.replace(hour=hour, minute=minute, second=second)
            commit_schedule.append(commit_time)

    # Sort commits chronologically
    commit_schedule.sort()

    total_commits = len(commit_schedule)
    unique_days = len(set(c.date() for c in commit_schedule))
    print(f"Planned total scheduled commits: {total_commits} across {unique_days} unique days.")

    # Get project files to incrementally add across commits
    all_files = get_untracked_and_modified_files()
    if not all_files:
        # Fallback to git ls-files if index is full
        out = run_cmd('git ls-files')
        all_files = [f.strip() for f in out.split('\n') if f.strip()]

    project_files = [f for f in all_files if f != "backdate_commits.py" and f != ".gitignore" and f != "CONTRIBUTIONS.md"]

    # First commit: add .gitignore
    if os.path.exists(".gitignore"):
        run_cmd("git add .gitignore")
        first_date = commit_schedule[0].strftime("%Y-%m-%dT%H:%M:%S")
        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = first_date
        env["GIT_COMMITTER_DATE"] = first_date
        run_cmd('git commit -m "Initial commit: Add gitignore configuration"', env=env)

    # Distribute project files across commits
    chunk_size = max(1, len(project_files) // total_commits) if total_commits > 0 else len(project_files)

    history_file = "CONTRIBUTIONS.md"
    with open(history_file, "w") as f:
        f.write("# Project Activity Log\n\n")

    commit_messages_pool = [
        "Initialize dashboard core components",
        "Setup energy API endpoints",
        "Configure Kubernetes deployment manifests",
        "Implement predictor ML pipeline",
        "Update task scheduler logic",
        "Refactor training scripts and dataset loaders",
        "Optimize energy consumption forecasting",
        "Update service package dependencies",
        "Add health check endpoints and k8s probes",
        "Implement data preprocessing pipelines",
        "Enhance dashboard visualization components",
        "Fix API error handling and response status",
        "Update Kubernetes service configurations",
        "Refactor predictor model evaluation metrics",
        "Improve scheduler batch processing performance",
        "Update model training hyperparameter settings",
        "Code refactoring and performance optimization",
        "Update project documentation and comments",
        "Minor bug fixes and dependency updates"
    ]

    for idx, ctime in enumerate(commit_schedule):
        iso_date = ctime.strftime("%Y-%m-%dT%H:%M:%S")
        date_display = ctime.strftime("%Y-%m-%d %H:%M:%S")

        # Add a chunk of project files
        start_idx = idx * chunk_size
        end_idx = (idx + 1) * chunk_size if idx < total_commits - 1 else len(project_files)
        files_to_add = project_files[start_idx:end_idx]

        for fpath in files_to_add:
            if os.path.exists(fpath):
                run_cmd(f'git add "{fpath}"')

        # Append to log to ensure commit content change
        with open(history_file, "a") as f:
            f.write(f"- Update logged on {date_display}\n")
        run_cmd(f'git add "{history_file}"')

        msg = random.choice(commit_messages_pool)
        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = iso_date
        env["GIT_COMMITTER_DATE"] = iso_date

        res = run_cmd(f'git commit -m "{msg}"', env=env)
        print(f"[{idx+1}/{total_commits}] {iso_date} - {msg}")

    # Final sweep: commit any leftover project files on July 30, 2026
    final_date = datetime(2026, 7, 30, 21, 45, 0).strftime("%Y-%m-%dT%H:%M:%S")
    run_cmd("git add .")
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = final_date
    env["GIT_COMMITTER_DATE"] = final_date
    run_cmd('git commit -m "Finalize project structure and configurations"', env=env)

    print("Backdated commits generation completed successfully!")

if __name__ == "__main__":
    main()

