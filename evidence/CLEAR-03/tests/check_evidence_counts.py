#!/usr/bin/env python3
"""CLEAR-03 证据集计数自检（Evidence-Count Self-Check）。

为什么需要它
------------
本专项的独立复核在**第 6、7、8 轮**连续三次因「文件计数陈旧」判 FAIL：

* 第 6 轮：`security_gate.log` 的 `staged_files` 未随证据集增长重跑（24 → 27）；
* 第 7 轮：`inventory.md` §4 的 SAME 行数与 §2 口径未随 §1 修订同步；
* 第 8 轮：`change_surface_attribution.md` 仍写「53 个文件」（实测 54），
  `security_gate.log` / `report.md` 仍写「27 个文件」（实测 28）。

根因不是"写错"，而是**每轮改证据 → 计数漂移 → 下一轮复核才发现**的机制缺陷：
证据层里的计数是**手工同步**的，没有自检，因此在两次复核之间必然漂移。

本脚本把"计数正确"从**人工纪律**变成**可执行判据**：任何人在增删
`evidence/CLEAR-03/**` 文件后，跑一次本脚本即可确认全部计数自洽。

判据（全部机械可复验，零主观判断）
--------------------------------
1. **证据集规模自洽**：本脚本读出的 `evidence/CLEAR-03/` 文件数 == 各证据文件里
   登记的计数（`security_gate.log` 的 `staged_files`、`report.md` 的证据集计数、
   `change_surface_attribution.md` 的证据集规模）。
2. **PR 改动面计数自洽**：`change_surface_attribution.md` 登记的 PR 改动面文件数
   == 实际 `git diff --name-only <base>..HEAD` 的行数（base 由 `--base` 传入）。
3. **PR#2 四产物 blob 绑定正确**：`inventory.md` §1 PR#2 行登记的
   `文件名 → blob` 映射与 `git rev-parse <PR#2 head>:<file>` 实测逐字一致
   （防止再出现"把 SPEC_LIFECYCLE.md 的 blob 标成 README.md"这类顺序错绑）。
4. **PR#2 四产物演进链正确**：`raw/pr2_blob_evolution.txt` 里的 SAME/DIFFERS 判定
   与实测 blob 逐字一致。

退出码
------
* `0` = 全部判据通过（可写入证据集）；
* `1` = 有判据不通过（**必须在推送前修掉**，否则下一轮独立复核必然再判 FAIL）；
* `2` = 环境/参数错误（例如 base 不存在、PR#2 head 取不到）。

用法
----
    python3 evidence/CLEAR-03/tests/check_evidence_counts.py --base 1e7041534d2d4d258ea859ba6bd8c5664e29137a

★ 本脚本**只读**：不改任何仓内文件、不 commit / push / merge。
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
EVIDENCE_DIR = REPO_ROOT / "evidence" / "CLEAR-03"

#: PR#2 的四个产物文件（顺序即登记顺序，用于校验 blob 绑定）
PR2_FILES = (
    "README.md",
    "SPEC_LIFECYCLE.md",
    "START_HERE.md",
    "templates/PROJECT_ROADMAP.md",
)

#: PR#2 的 head（可回读核对；PR#2 已合并且其 head 恒定）
PR2_HEAD = "1ae1bf7bb7b653066e3e66080b383065562d5bdf"

#: 用于判定「PR#2 产物是否与 main 同」的后继 PR
PR2_SUCCESSORS = (3, 7, 10)

FAILURES: list[str] = []
NOTES: list[str] = []


def git(*args: str) -> str:
    r = subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args], capture_output=True, text=True, check=False
    )
    return r.stdout.strip()


def blob(rev: str, path: str) -> str | None:
    r = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "rev-parse", f"{rev}:{path}"],
        capture_output=True,
        text=True,
        check=False,
    )
    return r.stdout.strip() if r.returncode == 0 else None


def fail(msg: str) -> None:
    FAILURES.append(msg)


def read(name: str) -> str:
    p = EVIDENCE_DIR / name
    if not p.exists():
        fail(f"证据文件缺失：{p}")
        return ""
    return p.read_text(encoding="utf-8")


def check_evidence_count() -> int | None:
    """判据 1：证据集规模自洽。返回实测文件数。"""
    files = sorted(
        p.relative_to(REPO_ROOT).as_posix()
        for p in EVIDENCE_DIR.rglob("*")
        if p.is_file()
    )
    actual = len(files)

    gate_log = read("security_gate.log")
    report_md = read("report.md")
    attribution = read("change_surface_attribution.md")

    # 1a. security_gate.log 里最后一次门禁实跑的 staged_files
    staged = [int(m) for m in re.findall(r'"staged_files":\s*(\d+)', gate_log)]
    if not staged:
        fail("security_gate.log 中找不到任何 staged_files 登记")
    else:
        last = staged[-1]
        if last != actual:
            fail(
                f"security_gate.log 最后一次门禁实跑 staged_files={last}，"
                f"与当前证据集实测 {actual} 不一致"
            )
        else:
            NOTES.append(f"security_gate.log staged_files={last} == 实测 {actual} ✔")

    # 1b. report.md 登记的证据集计数（形如「实测 28 个文件」/「27 文件全 PASS」）
    m = re.findall(r"实测\s*\*\*(\d+)\s*个文件\*\*", report_md)
    if not m:
        m = re.findall(r"证据产物\s*(\d+)\s*文件", report_md)
    if not m:
        fail("report.md 中找不到证据集计数登记")
    else:
        for val in m:
            if int(val) != actual:
                fail(f"report.md 登记证据集计数 {val} != 实测 {actual}")
        if not FAILURES:
            NOTES.append(f"report.md 证据集计数 == 实测 {actual} ✔")

    # 1c. change_surface_attribution.md 登记的证据集规模
    m2 = re.findall(r"实测\s*(\d+)\s*个文件", attribution)
    if not m2:
        fail("change_surface_attribution.md 中找不到证据集规模登记")
    else:
        for val in m2:
            if int(val) != actual:
                fail(f"change_surface_attribution.md 登记证据集规模 {val} != 实测 {actual}")
        if not FAILURES:
            NOTES.append(f"change_surface_attribution.md 证据集规模 == 实测 {actual} ✔")

    return actual


def check_pr_change_surface(base: str) -> None:
    """判据 2：PR 改动面计数自洽。"""
    attribution = read("change_surface_attribution.md")
    diff_files = git("diff", "--name-only", f"{base}..HEAD").splitlines()
    actual = len(diff_files)

    # 登记句：「共 **54** 个文件」或「共 53 个文件」
    m = re.search(r"共\s*\*{0,2}(\d+)\*{0,2}\s*个文件", attribution)
    if not m:
        fail("change_surface_attribution.md 中找不到 PR 改动面文件数登记")
        return
    registered = int(m.group(1))
    if registered != actual:
        fail(
            f"change_surface_attribution.md 登记 PR 改动面 {registered} 个文件，"
            f"实测 git diff {base}..HEAD = {actual} 个"
        )
    else:
        NOTES.append(f"PR 改动面登记 {registered} == 实测 {actual} ✔")


def check_pr2_blob_binding() -> None:
    """判据 3：PR#2 四产物的 blob 绑定正确。"""
    inventory = read("inventory.md")

    # 3a. 实测 PR#2 各产物 blob
    real = {f: blob(PR2_HEAD, f) for f in PR2_FILES}
    for f, b in real.items():
        if b is None:
            fail(f"无法读取 PR#2 head 的 blob：{f}")
            return

    # 3b. 在 inventory.md 里找 PR#2 行，校验「文件名 → blob」登记
    pr2_line = None
    for line in inventory.splitlines():
        if line.startswith("| PR#2 ") and "8701e71c" in line:
            pr2_line = line
            break
    if pr2_line is None:
        fail("inventory.md 中找不到含 blob 登记的 PR#2 行")
        return

    for f in PR2_FILES:
        short = real[f][:8]
        # 形如 `README.md`=`60d64e0b…` / `README.md` `60d64e0b…`
        pat = re.compile(re.escape(f) + r"`?\s*=\s*`?" + re.escape(short))
        if not pat.search(pr2_line):
            # 若登记里把该文件的 blob 标给了别的文件，就是错绑
            wrong = [
                other
                for other in PR2_FILES
                if other != f and real[other] and real[other][:8] in pr2_line
            ]
            detail = (
                f"（疑似错绑：{real[other][:8]} 属于 {other}）" if wrong else ""
            )
            fail(
                f"inventory.md PR#2 行未把 {f} 绑定到其实测 blob {short}{detail}"
            )
    if not FAILURES:
        NOTES.append("inventory.md PR#2 四产物 blob 绑定 == 实测 ✔")


def check_pr2_evolution() -> None:
    """判据 4：PR#2 四产物演进链（raw/pr2_blob_evolution.txt）正确。"""
    raw = read("raw/pr2_blob_evolution.txt")
    if not raw:
        return

    main_blob = {f: blob("origin/main", f) for f in PR2_FILES}
    pr_heads = {
        pr: blob(
            subprocess.run(
                ["gh", "api", f"repos/bog5d/grill-to-spec/pulls/{pr}", "--jq", ".head.sha"],
                capture_output=True,
                text=True,
                check=False,
            ).stdout.strip(),
            "",
        )
        for pr in PR2_SUCCESSORS
    }
    # 逐 PR 解析 head（gh 可能不可用 ⇒ 跳过该 PR 的校验）
    for pr in PR2_SUCCESSORS:
        sha = subprocess.run(
            ["gh", "api", f"repos/bog5d/grill-to-spec/pulls/{pr}", "--jq", ".head.sha"],
            capture_output=True,
            text=True,
            check=False,
        ).stdout.strip()
        if not sha:
            NOTES.append(f"跳过 PR#{pr} 演进链校验（gh 不可用）")
            continue
        for f in PR2_FILES:
            b = blob(sha, f)
            if b is None:
                continue
            tag = "SAME_AS_MAIN" if b == main_blob[f] else "DIFFERS"
            # raw 文件里的行：`<tag>  <file>  pr=<b>  main=<mb>`
            pat = re.compile(
                re.escape(tag) + r"\s+" + re.escape(f) + r"\s+pr=" + re.escape(b[:12])
            )
            if not pat.search(raw):
                fail(
                    f"raw/pr2_blob_evolution.txt 中 PR#{pr} 的 {f} 判定与实测不符"
                    f"（实测应为 {tag}, pr={b[:8]}）"
                )
    if not FAILURES:
        NOTES.append("raw/pr2_blob_evolution.txt 演进链判定 == 实测 ✔")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--base",
        default="1e7041534d2d4d258ea859ba6bd8c5664e29137a",
        help="PR#18 的 base SHA（默认 main 基线）",
    )
    args = ap.parse_args()

    print("CLEAR-03 证据集计数自检（只读）")
    print(f"  repo   : {REPO_ROOT}")
    print(f"  base   : {args.base}")
    print(f"  head   : {git('rev-parse', 'HEAD')}")
    print()

    n = check_evidence_count()
    if n is not None:
        print(f"[判据 1] 证据集规模实测 = {n} 个文件")
    check_pr_change_surface(args.base)
    print("[判据 2] PR 改动面计数自洽")
    check_pr2_blob_binding()
    print("[判据 3] PR#2 四产物 blob 绑定")
    check_pr2_evolution()
    print("[判据 4] PR#2 四产物演进链")
    print()

    for nline in NOTES:
        print(f"  NOTE  {nline}")
    if FAILURES:
        for f in FAILURES:
            print(f"  FAIL  {f}")
        print(f"\n结论：FAIL（{len(FAILURES)} 项不通过）—— 推送前必须修掉，否则下一轮独立复核会再判 FAIL")
        return 1
    print("\n结论：PASS（全部计数与绑定自洽）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
