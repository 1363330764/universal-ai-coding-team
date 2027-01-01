#!/usr/bin/env python3
"""Check V3 package invariants without running project or installed code."""
import argparse
from pathlib import Path
import re
import sys
try:
    import tomllib
except ImportError:
    tomllib = None

ROOT = Path(__file__).resolve().parents[1]
PHASES = {"architect": ("A", 0, 6), "developer": ("D", 0, 6),
          "tester": ("T", 1, 7), "reviewer": ("R", 1, 5)}
TEMPLATES = "TASK BATCH STATE APPROVAL ISSUE PROJECT_STATUS PROJECT_TEAM_README DECISIONS DEV HANDOFF PRD TRD REVIEW TEST_REPORT".split()
RESOURCES = {
    "references/PROTOCOL.md": "workflows/INDEPENDENT_SESSION_COLLABORATION.md",
    "references/TOOLING.md": "docs/TOOLING.md",
    "scripts/team.py": "scripts/team.py",
}
for key in TEMPLATES:
    RESOURCES[f"references/templates/{key}_TEMPLATE.md"] = f"templates/{key}_TEMPLATE.md"


def read(path):
    return path.read_text(encoding="utf-8-sig")


def validate(root, installed=None):
    errors = []

    def check(value, msg):
        if not value:
            errors.append(msg)

    def verify(path, terms):
        f = root / path
        if not f.is_file():
            errors.append("missing " + path)
            return ""
        body = read(f)
        for word in terms:
            check(word in body, f"{path} missing {word}")
        return body

    check({d.name for d in (root / "skills").iterdir() if d.is_dir()} == set(PHASES),
          "expected exactly four role folders")
    for role, (prefix, low, high) in PHASES.items():
        path = f"skills/{role}/SKILL.md"
        body = verify(path, ["references/PROTOCOL.md", "V3.0", "本角色"])
        fm = re.fullmatch(r"---\nname: ([a-z]+)\ndescription: ([^\n]+)\n---\n.*", body, re.S)
        check(fm and fm[1] == role and fm[2].strip(), f"{path} invalid V3 frontmatter")
        check(re.findall(r"^## ([A-Z][0-9]+) ", body, re.M) ==
              [prefix + str(n) for n in range(low, high+1)], f"{path} invalid phase order")
        verify(f"agents/{role}.md", [path])
        adapter = verify(f"adapters/codex/agents/{role}.toml",
                         [f'name = "{role}"', f"{role}/SKILL.md", "references/PROTOCOL.md"])
        if tomllib:
            try:
                check(tomllib.loads(adapter)["name"] == role, "role mismatch " + role)
            except (ValueError, KeyError) as e:
                errors.append(f"{role}: {e}")
        if installed:
            for dest, src in {**RESOURCES, "SKILL.md": path}.items():
                actual = installed / role / dest
                check(actual.is_file() and (root / src).is_file() and read(actual) == read(root / src),
                      f"missing or different: {actual}")

    for src in RESOURCES.values():
        verify(src, [])
    verify("skills/architect/SKILL.md", ["第一次正式审批", "第二次正式审批", "全部批次"])
    verify("skills/developer/SKILL.md", ["直单", "每批结束", "分支", "待复核"])
    verify("skills/tester/SKILL.md", ["NOT RUN", "复测", "独立"])
    verify("skills/reviewer/SKILL.md", ["PR", "复审", "不改产品代码"])
    verify("templates/STATE_TEMPLATE.md", ["# TASK-001", "- revision: 0", "- target: -",
                                          *["- " + r + ": -" for r in ("tester","reviewer","developer")]])
    verify("templates/APPROVAL_TEMPLATE.md", ["- status: PENDING", "- scope: -", "- source: -"])
    verify(RESOURCES["references/PROTOCOL.md"], ["SCHEMA-3.md","INCOMPLETE","NOT_REQUIRED",
                                                "有限并行","暂缓","revision","工作区"])
    for name in ("install.sh", "install.ps1"):
        verify("scripts/" + name, ["PROTOCOL.md", "TOOLING.md", "team.py", "templates", *PHASES])
    for pattern in ("*.md", "agents/*.md", "adapters/**/*.md", "adapters/**/*.toml",
                    "workflows/*.md", "docs/*.md", "templates/*.md", "skills/*/SKILL.md"):
        for doc in root.glob(pattern):
            data = read(doc)
            for url in re.findall(r"\]\(([^)]+)\)", data):
                if "://" not in url and not url.startswith("#"):
                    check((doc.parent / url.split("#")[0]).exists(), f"{doc.name}: broken link {url}")
            for stale in ("requirement-analysis Skill", "architecture-design Skill", "task-planning Skill",
                          "docs/ai-coding/", "the single active handoff", "TRD must be explicitly approved before task planning"):
                check(stale not in data, f"{doc.name}: stale instruction {stale}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--installed", type=Path, help="directory containing four installed roles")
    args = parser.parse_args()
    errors = validate(ROOT, args.installed)
    if errors:
        sys.exit("\n".join(errors))
    print("Validated 4 roles, 25 phase headings, 14 templates, adapters, links and shared resources.")
    if args.installed:
        print("Matched all four installed role bundles.")
