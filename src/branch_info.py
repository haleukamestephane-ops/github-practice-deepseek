#!/usr/bin/env python3
"""
Git Branch Info Script
Lists all branches and their latest commit messages.
"""

import subprocess


def get_git_branches():
    result = subprocess.run(['git', 'branch', '-a'],
                            capture_output=True, text=True)
    branches = [line.strip() for line in result.stdout.split('\n') if line]
    return branches


def get_last_commit(branch):
    branch = branch.replace('* ', '').strip()
    result = subprocess.run(
        ['git', 'log', '--oneline', '-1', branch], capture_output=True, text=True)
    return result.stdout.strip()


def main():
    print("=== Git Branches and Last Commits:\n")
    branches = get_git_branches()
    for branch in branches:
        commit = get_last_commit(branch)
        print(f" {branch}")
        print(f"    {commit}\n")


if __name__ == "__main__":
    main()
