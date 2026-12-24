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
5. **★ 现在时陈旧计数不得残留（第十轮独立复核坐实后新增）**：散文里凡是带
   「当前 / 目前 / 此刻 / 现在 / 现状 / 仍为 / 仍是 / 最新」这类**现在时标记**的
   规模叙述，其**紧随其后的第一个**「N 个文件」计数**必须等于实测证据集规模**。
   ⇒ 历史 RUN 的旧计数（如 RUN C 的 27）可以保留在**历史语境内**，
   但**不得**出现在「当前 PR head / 当前证据集」这种现在时断言里。
   （第十轮复核坐实的 3 条缺陷中有 2 条正是这种「现在时陈旧计数」。）
6. **★ 仓内一律禁用「现在时 + 40 位 SHA」的 head 绑定（第 12 轮复核返修后收口）**：
   登记文件（`report.md` / `change_surface_attribution.md` / `security_gate.log` /
   `inventory.md` / `inheritance.md` / `downstream_references.md`）里凡是**同时**出现
   **现在时标记**（当前 / 最新 / 现在 / 现状 / 目前 / 此刻 / 本候选 / 实时回读 / 现为）
   **与** 40 位 SHA 的句子 ⇒ **一律 FAIL，命中数必须为 0**。
   ⇒ 本判据**对历史语境不设豁免**（带「历史 / 当时 / 此前 / 第 N 轮 / 该轮 / 已作废 …」
   的句子同样算命中）：仓内措辞一律改成历史语境（轮次 + 被复核候选 SHA + 已被后续提交取代）。
   **机制级根因**：仓内文件无法绑定「包含自身的那个 commit 的 SHA」（自指哈希不可计算），
   且司仓代提交后 head 必然前移 ⇒ 仓内任何 now-tense 的 head 绑定**立即变陈旧**。
   ⇒ now-tense 的 head 绑定**只允许**出现在 PR#18 正文与需求 Issue#19（GitHub 侧，
   由司仓在代提交后即时改绑）。
   （第十一轮复核坐实：PR 正文与登记文件把**已作废** head 当成当前 head；
   第十二轮复核坐实：仓内登记文件把**当轮被复核候选**当现在时 head 绑定。）
7. **★ PR#18 正文的 head 绑定必须等于实时回读 head（第十一轮独立复核坐实后新增）**：
   读取 PR 正文（`gh api repos/bog5d/grill-to-spec/pulls/18 -q .body`，
   或 `--pr-body-file <file>` 离线复核），正文中**现在时**绑定的 40 位 SHA 必须
   == 实时回读的 PR head；且正文必须**存在**一处现在时绑定 == 该 head
   （否则报「PR 正文未把当前 head 绑定为实时回读值」）。
8. **★ 需求 Issue#19 的 head 绑定（软校验，不参与退出码）**：now-tense 的 head 绑定
   只允许出现在 PR#18 正文与 Issue#19；本判据回读 Issue#19 正文并登记其是否绑定
   实时 head，**仅作 NOTE 记录**，不因 Issue 侧未改绑而让本脚本 exit=1
   （Issue 侧改绑由司仓执行，不属本脚本职责）。
9. **★ 完备性断言守卫（第 15 轮独立复核 finding2 后新增；判据 1m）**：凡
   「已全部改写 / 全部一致 / 均已消解 / 都已经正 / 已全部消除」这类**整体性自述**，
   脚本必须能**机械列出**它所声称覆盖的**具体文件 + 位置**；无法机械核对者一律 FAIL。
   ⇒ 每条完备性断言所在行必须含**具体文件引用**（`*.md` / `*.log` / `*.py` /
   `*.json` / `*.txt` 或「本文件 / 本表 / NOTE X / 第 N 行」）；
   ⇒ 且它所引用的**仓内登记文件**必须在判据 1i（now-tense SHA）与判据 1n
   （同源范围断言）下**干净** ⇒ 「清单与实际改动不符」即 FAIL。
10. **★ 同源范围断言穷举（第 15 轮独立复核 finding1 后新增；判据 1n）**：扫描
    **全部登记文件 + PR#18 正文 + Issue#19**，命中「只追加 `evidence/CLEAR-03/**`」
    「只差 `evidence/CLEAR-03/**`」「应全部落在 `evidence/CLEAR-03/` 之下」等同源
    范围断言时**逐处输出文件 + 行号**；凡出现在**现在时语境**（所在行及其上下文
    2 行内无任何历史/失效标记）⇒ FAIL。
    ⇒ 本条按**断言类型穷举**，不按文件名单修 ⇒ 上轮漏改 `inventory.md` 抬头会被直接拦截。
11. **★ CI 覆盖口径一致性（第 15 轮独立复核 finding3/finding4 后新增；判据 1o）**：
    校验 `report.md`（及 `inheritance.md` 的 G7）关于「哪些测试被 CI 触发」的表述，
    与**当前候选 workflow 的实际命令**（`git show <候选>:.github/workflows/scp-harness-gate.yml`
    里的 `-p <发现模式>`）一致；不一致 ⇒ FAIL。
    ⇒ 具体三条：①`report.md` 必须写出 workflow 的实际 `-p` 模式；
    ②凡提到某个 `tests/test_*.py` 且带 CI 覆盖措辞的行，必须同时含实际模式
    或明确的否定措辞（不再被 / 未被 / 失去）；
    ③实际模式之外的测试文件**不得**被表述为「被 CI 触发」。

退出码
------
* `0` = 全部判据通过（可写入证据集）；
* `1` = 有判据不通过（**必须在推送前修掉**，否则下一轮独立复核必然再判 FAIL）；
* `2` = 环境/参数错误（例如 base 不存在、PR#2 head 取不到）。

用法
----
    python3 evidence/CLEAR-03/tests/check_evidence_counts.py --base 1e7041534d2d4d258ea859ba6bd8c5664e29137a
    python3 evidence/CLEAR-03/tests/check_evidence_counts.py --base 1e704153… --pr-body-file /tmp/pr18_body.txt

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

#: **机器可读计数哨兵**（2026-12-24 司仓）。
#:
#: 为什么加它：本脚本判据 1b 原先用正则从**散文**里抓计数
#: （`实测 **N 个文件**` / `证据产物 N 文件`）。实测发现两个真缺陷：
#:   ①正文实际写法是 `实测 **28** 个文件`（数字加粗、末尾无 `**`）⇒ 正则**抓不到**；
#:   ②回落正则命中的是**历史 RUN 的旧计数**（RUN C 的「证据产物 27 文件」）⇒
#:      把**历史叙述**当成「现状漂移」⇒ 脚本对自己的历史记录报 FAIL（假 FAIL）。
#:
#: 根因与前几轮同类：**计数靠"从散文里猜"**。修法 = 每个登记文件带同一枚
#: **机器可读哨兵**，脚本只认哨兵；同时新增「历史一致性」判据：散文里提到的
#: 每个历史门禁计数，都必须能在 `security_gate.log` 里找到对应的**实跑记录**
#: （⇒ 既是真门禁记录，也不是凭空数字）。
COUNT_MARKER = "CLEAR-03-EVIDENCE-COUNT"

#: **现在时标记**（判据 1h 用）。
#:
#: 背景（第十轮独立复核坐实）：`security_gate.log` 与 `report.md` 曾用现在时
#: 把当前 PR head 的证据集写成 27，而同一 head 实测 29。
#: 判据 1b/1c 只读哨兵、判据 1e 只要求「历史计数能在日志找到实跑记录」
#: ⇒ **拦截不了**「现在时 + 陈旧计数」这种叙述漂移（脚本 PASS 与散文现状矛盾）。
#:
#: 做法：把散文按句（`。` / `；` 为边界）切段；凡是段首出现现在时标记，
#: 就取该标记之后**第一个**「N 个文件」计数，并要求它 == 实测证据集规模。
#: 这样：历史 RUN 的旧计数留在历史语境内不误报；现在时却写旧计数必报 FAIL。
PRESENT_MARKER_RE = re.compile(r"当前|目前|此刻|(?<!出)现在|现状|仍为|仍是|最新")
COUNT_WITH_UNIT_RE = re.compile(r"(\d+)\s*\**\s*个文件")

#: **40 位 SHA**（head 绑定判据 1i / 1j 用）
SHA_RE = re.compile(r"\b[0-9a-f]{40}\b")

#: **截断式 SHA 片段**（≥8 位十六进制，判据 1i 用）。
#:
#: 背景（第 12 轮复核返修）：登记文件里还有一类**同义**的 now-tense head 绑定 ——
#: 「当前候选 head（实时回读）：`96af2f63e7af…`」这种**截断 SHA** 写法。
#: 它与 40 位 SHA 是同一个语义（绑定 head），必须一并禁用。
HEX_TOKEN_RE = re.compile(r"\b[0-9a-f]{8,40}\b")

#: 句子若同时提到 head / SHA，则其中的十六进制片段按「SHA 片段」从严处理。
HEAD_WORD_RE = re.compile(r"head|SHA|候选|提交", re.IGNORECASE)

#: **现在时标记**（head 绑定判据 1i / 1j 用）。
#:
#: 背景（第十一轮独立复核坐实）：PR#18 正文与登记文件把**已作废**的 head
#: 当成「当前 head」来绑定；第十轮的判据 1h 只管「N 个文件」计数，
#: **管不到 head 绑定** ⇒ 脚本 PASS 与现状叙述互相矛盾。
PRESENT_HEAD_MARKER_RE = re.compile(r"当前|最新|(?<!出)现在(?!时)|现状|目前|此刻|本候选|实时回读|现为")

#: **历史标记**（head 绑定判据 1i / 1j 用）：带这些词的句子判为历史语境，不计漂移。
#:
#: ★ 第 12 轮收口后，判据 1i **不再使用**历史标记做豁免（仓内一律禁用 now-tense
#: SHA 绑定措辞）；本正则只保留给判据 1j（PR#18 正文）与判据 1l（Issue#19 软校验）使用。
HISTORICAL_MARKER_RE = re.compile(
    r"历史|当时|此前|已作废|作废|上一候选|前一轮|上一轮|第\s*[一二三四五六七八九十\d]+\s*轮"
    r"|该轮|轮次|复核对象|复核候选"
)

#: **仓内登记文件**（散文层，判据 1i 扫描范围）。
#:
#: 只含**人工撰写的登记/说明文件**；`raw/**`（GitHub API 原始返回）与 `tests/*.log`
#: （工具原始输出）不承载人工断言，不纳入扫描。
REGISTRATION_FILES = (
    "report.md",
    "change_surface_attribution.md",
    "security_gate.log",
    "inventory.md",
    "inheritance.md",
    "downstream_references.md",
)

#: **同源范围断言**（判据 1n 用）。
#:
#: 背景（第 15 轮独立复核 finding1）：`inventory.md` 抬头在受保护路径隔离提交之后
#: 仍以现在时写「只追加 `evidence/CLEAR-03/**`」「只差 `evidence/CLEAR-03/**`」
#: 「结果应全部落在 `evidence/CLEAR-03/` 之下」⇒ 与实测（30 个路径 = 29 + 1）矛盾。
#: 上轮只改了**被点名的文件**，同源副本留在了别的文件里 ⇒ 机制级修法 = **按断言类型穷举**。
SCOPE_ASSERTION_RE = re.compile(
    r"只追加\s*`?evidence/CLEAR-03/"
    r"|只差\s*`?evidence/CLEAR-03/"
    r"|全部落在\s*`?evidence/CLEAR-03/"
)

#: **历史/失效标记**（判据 1n 用）：命中这些词 ⇒ 该同源范围断言属历史陈述，不判 FAIL。
SCOPE_HISTORICAL_MARKER_RE = re.compile(
    r"历史|当时|此前|已作废|作废|上一轮|前一轮|第\s*[0-9一二三四五六七八九十]+\s*轮"
    r"|该轮|原文写|本段原文|更正|不再成立|已不成立|已被推翻|失效|被实测推翻"
    r"|复核候选|被复核|断言更正"
)

#: **完备性断言**（判据 1m 用）：整体性自述（「已全部改写」之类）。
COMPLETENESS_RE = re.compile(
    r"(已全部|全部|均已|都已)[^。；\n]{0,16}(改写|改绑|一致|消解|修正|重算|改为|同步|消除|清理)"
)

#: **具体位置引用**（判据 1m 用）：完备性断言必须落到具体文件 / 位置。
FILE_REF_RE = re.compile(
    r"[A-Za-z0-9_./-]+\.(?:md|log|py|json|txt|yml)"
    r"|本文件|本表|NOTE\s+[A-Z]|第\s*\d+\s*[–\-—~]?\s*\d*\s*行"
)

#: **CI 覆盖措辞**（判据 1o 用）与**测试文件引用**。
CI_COVERAGE_RE = re.compile(r"CI\s*触发|CI\s*覆盖|间接覆盖|CI\s*门禁|单测覆盖|被\s*CI")
TEST_FILE_RE = re.compile(r"tests/(test_[A-Za-z0-9_]+\.py)")
#: **否定措辞**（判据 1o 用）：CI 覆盖句若带这些词，说明它是在说「不再被 CI 触发」。
CI_NEGATION_RE = re.compile(r"不再被|未再被|未被|失去|未触发|不得")

#: **PR#18 正文的 head 占位符**（判据 1j 用）。
#:
#: 背景（第 15 轮返修单交付契约）：now-tense 的 head 绑定**不得写死新的 head SHA**
#: （司仓代提交后 head 必然前移 ⇒ 必然陈旧）⇒ 正文改用占位符，由司仓按回读值改绑；
#: 任何**字面**的 now-tense 陈旧 SHA 仍按判据 1j 判 FAIL。
HEAD_PLACEHOLDER = "{{PR18_HEAD_SHA}}"

#: **现在时「最新实跑 = RUN <字母>」绑定**（判据 1k 用）。
#:
#: 背景（第十一轮独立复核坐实 + 同类缺陷的机械化）：`security_gate.log` 曾用现在时
#: 把「最新实跑」绑在某个 RUN 字母上，而同文件已追加更新的 RUN ⇒ 叙述漂移。
#: 判据 = 凡是「最新实跑 = RUN X」这种现在时绑定，X 必须 == 本文件**最后一个** RUN 段头。
LATEST_RUN_CLAIM_RE = re.compile(r"最新(?:且有效的)?(?:门禁)?实跑\s*=\s*RUN\s*([A-Z])")


def read_marker(text: str) -> int | None:
    """读机器可读计数哨兵 `<!-- CLEAR-03-EVIDENCE-COUNT: N -->`。"""
    m = re.search(rf"<!--\s*{re.escape(COUNT_MARKER)}\s*:\s*(\d+)\s*-->", text)
    return int(m.group(1)) if m else None


def recorded_gate_counts(gate_log: str) -> list[int]:
    """`security_gate.log` 里每一次门禁实跑的 `staged_files`（按出现顺序）。"""
    return [int(x) for x in re.findall(r'"staged_files":\s*(\d+)', gate_log)]


def evidence_layer_counts(gate_log: str) -> list[int]:
    """**证据层 RUN**（段头含 `evidence/CLEAR-03/**`）的实跑计数序列。

    RUN A / RUN B 测的是**代码候选面**（RUN B 刻意排除 `.github/` 改动）
    ⇒ 它们的 `staged_files` 与证据集规模**不同口径**，不并入本序列。
    """
    out: list[int] = []
    for block in re.split(r"(?m)^===== ", gate_log):
        if not block.startswith("RUN ") or "evidence/CLEAR-03/**" not in block.split("\n", 1)[0]:
            continue
        m = re.search(r'"staged_files":\s*(\d+)', block)
        if m:
            out.append(int(m.group(1)))
    return out


def present_tense_count_claims(text: str) -> list[tuple[str, int, str]]:
    """散文里「现在时标记 + 紧随其后的第一个计数」的断言。

    返回 [(现在时标记, 声称的计数, 所在句子片段)]。
    句子边界取 `。` / `；`（**不**取换行 ⇒ 跨行的现在时断言同样能被抓到，
    这正是第十轮复核坐实的那种写法）。
    """
    out: list[tuple[str, int, str]] = []
    for m in PRESENT_MARKER_RE.finditer(text):
        end = len(text)
        for stop in ("。", "；"):
            i = text.find(stop, m.end())
            if i != -1:
                end = min(end, i)
        window = text[m.end():end]
        c = COUNT_WITH_UNIT_RE.search(window)
        if c:
            excerpt = text[max(0, m.start() - 20): min(len(text), end)][:160].replace("\n", " ")
            out.append((m.group(0), int(c.group(1)), excerpt))
    return out


def live_pr_head() -> str | None:
    """实时回读的 PR#18 head（`gh api` 优先，失败回落本地 HEAD）。"""
    r = subprocess.run(
        ["gh", "api", "repos/bog5d/grill-to-spec/pulls/18", "-q", ".head.sha"],
        capture_output=True,
        text=True,
        check=False,
    )
    sha = r.stdout.strip()
    if re.fullmatch(r"[0-9a-f]{40}", sha):
        return sha
    local = git("rev-parse", "HEAD")
    return local if re.fullmatch(r"[0-9a-f]{40}", local) else None


def present_tense_head_claims(text: str, honor_historical: bool = True) -> list[tuple[str, str]]:
    """登记文件里「现在时句子 + 40 位 SHA」的绑定断言。

    返回 [(sha, 句子片段)]。`honor_historical=True` 时，句子里带**历史标记**的
    判为历史语境、不计（判据 1j 用）；`honor_historical=False` 时**不做任何豁免**
    ⇒ 命中即违规（判据 1i 用：仓内一律禁用 now-tense 的 SHA 绑定措辞）。
    """
    out: list[tuple[str, str]] = []
    for sent in re.split(r"[。；\n]", text):
        if not sent.strip():
            continue
        if not PRESENT_HEAD_MARKER_RE.search(sent):
            continue
        if honor_historical and HISTORICAL_MARKER_RE.search(sent):
            continue
        for m in SHA_RE.finditer(sent):
            out.append((m.group(0), sent.strip()[:160]))
    return out


def check_no_present_tense_sha_binding() -> None:
    """判据 1i（第 12 轮收口）：仓内登记文件**一律禁止**「现在时 + 40 位 SHA」绑定。

    机制级根因（第 12 轮独立复核坐实）：仓内文件无法绑定「包含自身的那个 commit 的 SHA」
    （自指哈希不可计算），且司仓代提交后候选 head 必然前移 ⇒ 席写在**仓内**证据文件里的
    「now-tense head 绑定 = 被复核候选」立即变陈旧 ⇒ 自检判 FAIL、下一轮复核再判 FAIL。
    ⇒ 仓内措辞一律改成**历史语境**（轮次 + 被复核候选 SHA + 已被后续提交取代），
    now-tense 的 head 绑定只保留在 PR#18 正文与需求 Issue#19（GitHub 侧）。

    本判据**对历史语境不设豁免**：命中数必须为 0。
    """
    hits = 0
    for name in REGISTRATION_FILES:
        text = read(name)
        for sha, sent in present_tense_head_claims(text, honor_historical=False):
            hits += 1
            fail(
                f"{name} 存在**仓内 now-tense head 绑定**（第 12 轮复核坐实的机制级缺陷）："
                f"同一句里同时出现现在时标记与 40 位 SHA `{sha[:12]}…`"
                f"（仓内一律禁用 now-tense 的 SHA 绑定措辞；改写为历史语境：轮次 + "
                f"被复核候选 SHA + 「已被后续提交取代」；原文片段：…{sent}…）"
            )
        # 截断式 SHA 片段的同义 now-tense 绑定（例：「当前候选 head（实时回读）：`96af2f63e7af…`」）
        # ⇒ 句中带**历史标记**者判为历史语境（轮次 / 已作废 / 复核候选 …），不计。
        for sent in re.split(r"[。；\n]", text):
            if not sent.strip():
                continue
            if not PRESENT_HEAD_MARKER_RE.search(sent):
                continue
            if HISTORICAL_MARKER_RE.search(sent):
                continue
            if not HEAD_WORD_RE.search(sent):
                continue
            for m in HEX_TOKEN_RE.finditer(sent):
                hits += 1
                fail(
                    f"{name} 存在**仓内 now-tense head 绑定（截断 SHA 片段形态）**"
                    f"（第 12 轮复核坐实的同类缺陷）：同一句里同时出现现在时标记与 "
                    f"十六进制片段 `{m.group(0)}`（仓内一律禁用 now-tense 的 SHA 绑定措辞；"
                    f"原文片段：…{sent.strip()[:160]}…）"
                )
    if hits == 0:
        NOTES.append(
            f"{len(REGISTRATION_FILES)} 个仓内登记文件均**无**「现在时 + SHA（含截断片段）」绑定"
            f"（命中数 = 0；now-tense head 绑定只保留在 PR#18 正文与 Issue#19）✔"
        )


def check_pr_body_head_binding(live_head: str | None, pr_body_file: str | None) -> None:
    """判据 1j：PR#18 正文的 head 绑定必须 == 实时回读 head，且必须存在该绑定。"""
    if pr_body_file:
        p = Path(pr_body_file)
        if not p.exists():
            fail(f"--pr-body-file 不存在：{p}")
            return
        body = p.read_text(encoding="utf-8")
        origin = f"file {pr_body_file}"
    else:
        r = subprocess.run(
            ["gh", "api", "repos/bog5d/grill-to-spec/pulls/18", "-q", ".body"],
            capture_output=True,
            text=True,
            check=False,
        )
        if r.returncode != 0 or not r.stdout.strip():
            NOTES.append("跳过判据 1j（gh 不可用，无法读取 PR 正文）")
            return
        body = r.stdout
        origin = "gh api repos/bog5d/grill-to-spec/pulls/18 -q .body"
    if live_head is None:
        NOTES.append("跳过判据 1j（取不到实时 PR head）")
        return

    bad: list[tuple[str, str]] = []
    bound = False
    placeholder = HEAD_PLACEHOLDER in body
    for sent in re.split(r"[。；\n]", body):
        if not sent.strip():
            continue
        present = bool(PRESENT_HEAD_MARKER_RE.search(sent))
        historical = bool(HISTORICAL_MARKER_RE.search(sent))
        for m in SHA_RE.finditer(sent):
            sha = m.group(0)
            if not present or historical:
                continue
            if sha == live_head:
                bound = True
            else:
                bad.append((sha, sent.strip()[:160]))
    for sha, sent in bad:
        fail(
            f"PR#18 正文存在**现在时陈旧 head 绑定**：绑定 {sha[:12]}…，"
            f"实时回读的 PR head = {live_head[:12]}…"
            f"（第十一轮独立复核坐实的同类缺陷；来源 {origin}；原文片段：…{sent}…）"
        )
    if not bad and bound:
        NOTES.append(
            f"PR#18 正文的现在时 head 绑定 == 实时 head {live_head[:12]}…（来源 {origin}）✔"
        )
    elif not bad and placeholder:
        NOTES.append(
            f"PR#18 正文使用 head 占位符 `{HEAD_PLACEHOLDER}`（来源 {origin}）"
            f"：由司仓在代提交后按实时回读值改绑；字面 now-tense 陈旧 SHA 命中数 = 0 ✔"
        )
    elif not bad and not bound:
        fail(
            f"PR#18 正文未把当前 head 绑定为实时回读值 {live_head[:12]}…，"
            f"也未使用占位符 `{HEAD_PLACEHOLDER}`（来源 {origin}）"
        )


def check_issue_body_head_binding(issue_body_file: str | None) -> None:
    """判据 1l（软校验）：需求 Issue#19 正文是否绑定实时 head。

    now-tense 的 head 绑定**只允许**出现在 PR#18 正文与 Issue#19（GitHub 侧）。
    Issue 侧的改绑由司仓执行 ⇒ 本判据**只登记、不判 FAIL**（不参与退出码），
    避免把「司仓未改绑 Issue」误判成本席的交付缺陷。
    """
    if issue_body_file:
        p = Path(issue_body_file)
        if not p.exists():
            NOTES.append(f"跳过判据 1l（--issue-body-file 不存在：{p}）")
            return
        body = p.read_text(encoding="utf-8")
        origin = f"file {issue_body_file}"
    else:
        r = subprocess.run(
            ["gh", "api", "repos/bog5d/grill-to-spec/issues/19", "-q", ".body"],
            capture_output=True,
            text=True,
            check=False,
        )
        if r.returncode != 0 or not r.stdout.strip():
            NOTES.append("跳过判据 1l（gh 不可用，无法读取 Issue#19 正文）")
            return
        body = r.stdout
        origin = "gh api repos/bog5d/grill-to-spec/issues/19 -q .body"
    live = live_pr_head()
    shas = SHA_RE.findall(body)
    live_short = (live or "未知")[:12]
    if live and live in shas:
        NOTES.append(f"Issue#19 正文绑定实时 head {live_short}…（来源 {origin}）✔（软校验）")
    else:
        NOTES.append(
            f"Issue#19 正文未绑定实时 head {live_short}…"
            f"（来源 {origin}；**软校验，不参与退出码**：Issue 侧改绑由司仓执行）"
        )


def scope_assertion_hits(text: str) -> list[tuple[int, str]]:
    """同源范围断言命中（文件内行号 + 原文行）。"""
    out: list[tuple[int, str]] = []
    for i, line in enumerate(text.splitlines(), 1):
        if SCOPE_ASSERTION_RE.search(line):
            out.append((i, line))
    return out


def now_tense_scope_hits(text: str) -> list[tuple[int, str]]:
    """**现在时语境**下的同源范围断言（所在行及其上下文 2 行内无历史/失效标记）。"""
    lines = text.splitlines()
    out: list[tuple[int, str]] = []
    for i, line in enumerate(lines, 1):
        if not SCOPE_ASSERTION_RE.search(line):
            continue
        lo = max(0, i - 3)
        hi = min(len(lines), i + 2)
        window = "\n".join(lines[lo:hi])
        if not SCOPE_HISTORICAL_MARKER_RE.search(window):
            out.append((i, line))
    return out


def now_tense_sha_hits(text: str) -> list[tuple[str, str]]:
    """（借用判据 1i 的规则）某文件内的 now-tense SHA 绑定命中。"""
    return present_tense_head_claims(text, honor_historical=False)


def fetch_pr_body(pr_body_file: str | None) -> tuple[str, str]:
    """取 PR#18 正文（优先本地副本，否则 `gh api` 实时回读）。"""
    if pr_body_file:
        p = Path(pr_body_file)
        if p.exists():
            return p.read_text(encoding="utf-8"), f"file {pr_body_file}"
        return "", f"file {pr_body_file}（不存在）"
    r = subprocess.run(
        ["gh", "api", "repos/bog5d/grill-to-spec/pulls/18", "-q", ".body"],
        capture_output=True,
        text=True,
        check=False,
    )
    return r.stdout, "gh api repos/bog5d/grill-to-spec/pulls/18 -q .body"


def fetch_issue_body(issue_body_file: str | None) -> tuple[str, str]:
    """取需求 Issue#19 正文（优先本地副本，否则 `gh api` 实时回读）。"""
    if issue_body_file:
        p = Path(issue_body_file)
        if p.exists():
            return p.read_text(encoding="utf-8"), f"file {issue_body_file}"
        return "", f"file {issue_body_file}（不存在）"
    r = subprocess.run(
        ["gh", "api", "repos/bog5d/grill-to-spec/issues/19", "-q", ".body"],
        capture_output=True,
        text=True,
        check=False,
    )
    return r.stdout, "gh api repos/bog5d/grill-to-spec/issues/19 -q .body"


def check_scope_assertions(scope_texts: dict[str, str]) -> None:
    """判据 1n（第 15 轮独立复核 finding1 后新增）：同源范围断言**逐处穷举**。

    机制级根因：上轮只改了**被点名的文件**，同一句错误断言在别的文件里留了同源副本
    ⇒ 修法必须按**断言类型**穷举，而不是按文件名单修。
    """
    total = 0
    dirty = 0
    for origin, text in scope_texts.items():
        dirty_pairs = set(now_tense_scope_hits(text))
        for lineno, line in scope_assertion_hits(text):
            total += 1
            if (lineno, line) in dirty_pairs:
                dirty += 1
                fail(
                    f"{origin} 第 {lineno} 行存在**现在时同源范围断言**"
                    f"（第 15 轮独立复核 finding1 的同类缺陷）：…{line.strip()[:150]}…"
                    f"（该断言在受保护路径隔离之后不再成立；请改为历史语境或写出实测口径）"
                )
            else:
                NOTES.append(
                    f"{origin} 第 {lineno} 行命中同源范围断言（历史/失效语境，不判 FAIL）："
                    f"…{line.strip()[:80]}…"
                )
    NOTES.append(
        f"同源范围断言穷举：共命中 {total} 处（现在时语境 {dirty} 处）"
        f"—— 范围 = 全部登记文件 + PR#18 正文 + Issue#19"
    )


def check_completeness_claims(scope_texts: dict[str, str]) -> None:
    """判据 1m（第 15 轮独立复核 finding2 后新增）：完备性断言必须**可机械核对**。

    要求：凡「已全部改写 / 全部一致 / 均已消解 / 已全部消除」这类整体性自述，
    所在行必须能机械列出它声称覆盖的**具体文件 + 位置**；且它引用的仓内登记文件
    必须在判据 1i / 1n 下干净 ⇒ 「清单与实际改动不符」即 FAIL。
    """
    clean_cache: dict[str, bool] = {}
    hits = 0
    for origin, text in scope_texts.items():
        for lineno, line in enumerate(text.splitlines(), 1):
            if not COMPLETENESS_RE.search(line):
                continue
            hits += 1
            refs = sorted(set(FILE_REF_RE.findall(line)))
            if not refs:
                fail(
                    f"{origin} 第 {lineno} 行存在**无法机械核对的完备性断言**："
                    f"…{line.strip()[:150]}…"
                    f"（第 15 轮返修单要求：完备性断言必须落到具体文件/位置，"
                    f"否则一律 FAIL；请删除或改为逐处清单）"
                )
                continue
            bad_refs: list[str] = []
            for ref in refs:
                base = ref.split("/")[-1]
                if base not in REGISTRATION_FILES:
                    continue
                if base not in clean_cache:
                    txt = scope_texts.get(base, "")
                    clean_cache[base] = not now_tense_sha_hits(txt) and not now_tense_scope_hits(txt)
                if not clean_cache[base]:
                    bad_refs.append(base)
            if bad_refs:
                fail(
                    f"{origin} 第 {lineno} 行的完备性断言与仓内事实不符："
                    f"它声称覆盖 {bad_refs}，但这些文件在判据 1i / 1n 下**不干净**"
                    f"（仍有 now-tense head 绑定或现在时同源范围断言）"
                )
            else:
                NOTES.append(
                    f"{origin} 第 {lineno} 行的完备性断言已落到具体位置 {refs}（供人核对）"
                )
    if hits == 0:
        NOTES.append("未命中任何完备性断言")


def workflow_discover_pattern() -> str | None:
    """当前候选 workflow 的**实际**测试发现模式（`-p <pattern>`）。"""
    wf = git("show", "HEAD:.github/workflows/scp-harness-gate.yml")
    if not wf:
        return None
    m = re.search(r"unittest\s+discover\s+-s\s+tests\s+-p\s+(\S+)", wf)
    return m.group(1) if m else None


def check_ci_coverage_consistency() -> None:
    """判据 1o（第 15 轮独立复核 finding3/finding4 后新增）：CI 覆盖口径一致性。

    口径：当前候选 workflow 的实际发现模式 = `-p <pattern>`（从 workflow 原文提取）。
    ①`report.md` 必须写出该模式；②凡提到某个 `tests/test_*.py` 且带 CI 覆盖措辞的行，
    必须同时含该模式或明确的否定措辞；③不在该模式之内的测试文件不得被写成「被 CI 触发」。
    """
    pattern = workflow_discover_pattern()
    if not pattern:
        fail("无法从当前候选的 .github/workflows/scp-harness-gate.yml 提取测试发现模式（`-p`）")
        return
    report_md = read("report.md")
    if f"-p {pattern}" not in report_md:
        fail(
            f"report.md 未写出当前候选 workflow 的实际测试发现模式 `-p {pattern}`"
            f"（第 15 轮独立复核 finding4 的同类缺陷：CI 覆盖口径必须与 workflow 原文一致）"
        )
    else:
        NOTES.append(f"report.md 已写出当前 workflow 的实际发现模式 `-p {pattern}` ✔")
    for name in ("report.md", "inheritance.md"):
        text = read(name)
        for lineno, line in enumerate(text.splitlines(), 1):
            if not CI_COVERAGE_RE.search(line):
                continue
            tests = sorted(set(TEST_FILE_RE.findall(line)))
            if not tests:
                continue
            ok = (f"-p {pattern}" in line) or bool(CI_NEGATION_RE.search(line))
            if not ok:
                fail(
                    f"{name} 第 {lineno} 行提到 {tests} 且带 CI 覆盖措辞，"
                    f"但既未写出当前 workflow 的实际发现模式 `-p {pattern}`，"
                    f"也未写明否定措辞（不再被 / 未被 / 失去）"
                    f"（第 15 轮独立复核 finding4 的同类缺陷；原文片段：…{line.strip()[:150]}…）"
                )
            else:
                NOTES.append(
                    f"{name} 第 {lineno} 行的 CI 覆盖表述与 `-p {pattern}` 口径一致 ✔"
                )


def last_run_letter(gate_log: str) -> str | None:
    """本文件**最后一个** RUN 段头的字母（即最新一次门禁实跑）。"""
    letters = re.findall(r"(?m)^===== RUN ([A-Z])\b", gate_log)
    return letters[-1] if letters else None


def check_latest_run_claim(gate_log: str, report_md: str, attribution: str) -> None:
    """判据 1k：现在时「最新实跑 = RUN X」必须指向本文件最后一个 RUN 段头。"""
    last = last_run_letter(gate_log)
    if last is None:
        fail("security_gate.log 中找不到任何 `===== RUN <字母>` 段头")
        return
    hits = 0
    for name, text in (
        ("report.md", report_md),
        ("change_surface_attribution.md", attribution),
        ("security_gate.log", gate_log),
    ):
        for m in LATEST_RUN_CLAIM_RE.finditer(text):
            if m.group(1) != last:
                hits += 1
                fail(
                    f"{name} 的现在时断言把最新实跑绑定为 RUN {m.group(1)}，"
                    f"但本文件最后一个 RUN 段头是 RUN {last}"
                    f"（第十一轮独立复核坐实的同类缺陷：现在时 + 陈旧绑定）"
                )
    if hits == 0:
        NOTES.append(f"现在时「最新实跑」绑定 == 最后一个 RUN 段头（RUN {last}）✔")


def mentioned_counts(text: str) -> list[int]:
    """散文中被提及的门禁计数（每一条都必须能在门禁日志里找到对应实跑记录）。"""
    vals: list[int] = []
    vals += [int(x) for x in re.findall(r'实测\s*\*\*(\d+)\s*个文件\*\*', text)]
    vals += [int(x) for x in re.findall(r'证据产物\s*(\d+)\s*文件', text)]
    vals += [int(x) for x in re.findall(r'staged_files=(\d+)', text)]
    return vals


def gate_run_count(gate_log: str) -> int:
    """门禁实跑总次数（RUN A/B/C/… 段头计数）。"""
    return len(re.findall(r"(?m)^===== RUN [A-Z]\b", gate_log))


def mentioned_run_counts(text: str) -> list[int]:
    """散文中被提及的门禁**实跑次数**（如「三次实跑」「5 次实跑」）。"""
    cn = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}
    out: list[int] = []
    for m in re.finditer(r"([一二三四五六七八九十]|\d+)\s*次实跑", text):
        tok = m.group(1)
        out.append(cn[tok] if tok in cn else int(tok))
    for m in re.finditer(r"\*\*(\d+)\s*次实跑\*\*", text):
        out.append(int(m.group(1)))
    return out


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
        # 排除 Python 运行时产物：它们不在 git 树里（`git ls-tree` 不含），
        # 若计入会让实测规模与门禁实跑口径不一致（实测踩坑：一次 import 产生
        # `tests/__pycache__/*.pyc` 就把实测规模从 29 顶成 30）。
        and "__pycache__" not in p.parts
        and p.suffix != ".pyc"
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

    # 1b. report.md 登记的证据集计数 —— **机器可读哨兵**（不再从散文里猜）
    mv = read_marker(report_md)
    if mv is None:
        fail(
            f"report.md 中找不到机器可读计数哨兵 "
            f"<!-- {COUNT_MARKER}: N -->（旧版从散文正则抓计数 ⇒ 假 FAIL）"
        )
    elif mv != actual:
        fail(f"report.md 计数哨兵 {mv} != 实测 {actual}")
    else:
        NOTES.append(f"report.md 计数哨兵 {mv} == 实测 {actual} ✔")

    # 1c. change_surface_attribution.md 登记的证据集规模 —— 同一枚哨兵
    ma = read_marker(attribution)
    if ma is None:
        fail(
            f"change_surface_attribution.md 中找不到机器可读计数哨兵 "
            f"<!-- {COUNT_MARKER}: N -->"
        )
    elif ma != actual:
        fail(f"change_surface_attribution.md 计数哨兵 {ma} != 实测 {actual}")
    else:
        NOTES.append(f"change_surface_attribution.md 计数哨兵 {ma} == 实测 {actual} ✔")

    # 1d. ★ 证据层实跑序列单调不减，且最后一次 == 实测
    #     ★ 口径：只对**证据层 RUN**（段头含 `evidence/CLEAR-03/**`）判单调不减。
    #     RUN A（whole candidate 26 paths）与 RUN B（candidate WITHOUT .github/ 25 paths）
    #     测的是**代码候选面**且刻意排除 CI 改动 ⇒ 26 → 25 是**范围不同**，不是规模回退，
    #     不能并入证据层序列判单调（否则会把口径差异误判为漂移）。
    seq = evidence_layer_counts(gate_log)
    for prev, cur in zip(seq, seq[1:]):
        if cur < prev:
            fail(f"security_gate.log 证据层实跑计数非单调不减：{prev} → {cur}")
    if seq and seq[-1] != actual:
        fail(f"security_gate.log 最后一次证据层实跑 staged_files={seq[-1]} != 实测 {actual}")
    elif seq:
        NOTES.append(f"security_gate.log 证据层实跑序列 {seq} 单调不减且末位 == 实测 ✔")

    # 1e. ★ 散文里提到的每个历史门禁计数，都必须能在门禁日志里找到对应实跑记录
    #     （⇒ 既防止"凭空数字"，又不再把历史 RUN 的旧计数误判为现状漂移）
    known = set(recorded_gate_counts(gate_log))
    for name, text in (("report.md", report_md), ("change_surface_attribution.md", attribution)):
        for v in mentioned_counts(text):
            if v not in known:
                fail(
                    f"{name} 提到门禁计数 {v}，但 security_gate.log 无对应实跑记录"
                    f"（实跑记录集合 {sorted(known)}）"
                )
    if not FAILURES:
        NOTES.append("散文中提及的门禁计数均可在门禁日志找到对应实跑记录 ✔")

    # 1f. ★ 门禁**实跑次数**在正文与日志之间一致
    #     （第九轮独立复核坐实：report.md 写「3 次实跑」，同 head 日志实为 RUN A–E 共 5 次）
    actual_runs = gate_run_count(gate_log)
    for name, text in (("report.md", report_md), ("change_surface_attribution.md", attribution)):
        for v in mentioned_run_counts(text):
            if v != actual_runs:
                fail(
                    f"{name} 写门禁实跑 {v} 次，但 security_gate.log 实为 {actual_runs} 次"
                    f"（RUN A–{chr(64 + actual_runs)}）"
                )
    if not FAILURES:
        NOTES.append(f"正文门禁实跑次数 == 日志实跑 {actual_runs} 次 ✔")

    # 1g. ★ 改动面**不得含本机绝对路径**（第九轮独立复核坐实）
    #     （红线：证据层产物不得泄漏本机路径）
    for name, text in (
        ("report.md", report_md),
        ("change_surface_attribution.md", attribution),
        ("security_gate.log", gate_log),
    ):
        hits = re.findall(r"/(?:Users|home|Volumes)/[^\s`'\")|]+", text)
        if hits:
            fail(f"{name} 含本机绝对路径 {sorted(set(hits))[:3]}（红线：证据层不得泄漏本机路径）")
    if not FAILURES:
        NOTES.append("证据层三个登记文件均无本机绝对路径 ✔")

    # 1h. ★ 现在时陈旧计数（第十轮独立复核坐实后新增）
    #     散文里带现在时标记的规模断言，其第一个「N 个文件」必须 == 实测。
    drift_hits = 0
    for name, text in (
        ("report.md", report_md),
        ("change_surface_attribution.md", attribution),
        ("security_gate.log", gate_log),
    ):
        for marker, claimed, excerpt in present_tense_count_claims(text):
            if claimed != actual:
                drift_hits += 1
                fail(
                    f"{name} 存在**现在时陈旧计数**：标记「{marker}」后紧跟的计数 "
                    f"= {claimed} 个文件，但实测证据集规模 = {actual} 个文件"
                    f"（第十轮独立复核坐实的同类缺陷；原文片段：…{excerpt}…）"
                )
    if drift_hits == 0:
        NOTES.append(
            f"三个登记文件均无「现在时 + 陈旧计数」断言（现在时计数均 == 实测 {actual}）✔"
        )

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
        short = (real[f] or "")[:8]
        # 形如 `README.md`=`60d64e0b…` / `README.md` `60d64e0b…`
        pat = re.compile(re.escape(f) + r"`?\s*=\s*`?" + re.escape(short))
        if not pat.search(pr2_line):
            # 若登记里把该文件的 blob 标给了别的文件，就是错绑
            wrong = [
                other
                for other in PR2_FILES
                if other != f and real.get(other) and (real[other] or "")[:8] in pr2_line
            ]
            detail = (
                f"（疑似错绑：{(real[wrong[0]] or '')[:8]} 属于 {wrong[0]}）" if wrong else ""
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
    ap.add_argument(
        "--pr-body-file",
        default=None,
        help="PR#18 正文的本地副本（默认用 gh api 实时回读）；用于离线复核/反向测试",
    )
    ap.add_argument(
        "--issue-body-file",
        default=None,
        help="需求 Issue#19 正文的本地副本（默认用 gh api 实时回读）；软校验用",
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
    print("[判据 1h] 现在时陈旧计数拦截（散文现状叙述 == 实测）")
    check_latest_run_claim(
        read("security_gate.log"), read("report.md"), read("change_surface_attribution.md")
    )
    check_pr_change_surface(args.base)
    print("[判据 2] PR 改动面计数自洽")
    check_pr2_blob_binding()
    print("[判据 3] PR#2 四产物 blob 绑定")
    check_pr2_evolution()
    print("[判据 4] PR#2 四产物演进链")
    live = live_pr_head()
    print(f"[判据 1i] 仓内 now-tense SHA 绑定拦截（命中数必须 = 0；实时回读 head = {live}）")
    check_no_present_tense_sha_binding()
    print("[判据 1j] PR#18 正文 head 绑定实时核对")
    check_pr_body_head_binding(live, args.pr_body_file)
    print("[判据 1l] 需求 Issue#19 正文 head 绑定（软校验，不参与退出码）")
    check_issue_body_head_binding(args.issue_body_file)
    scope_texts: dict[str, str] = {name: read(name) for name in REGISTRATION_FILES}
    pr_body, _ = fetch_pr_body(args.pr_body_file)
    if pr_body:
        scope_texts["PR#18 正文"] = pr_body
    issue_body, _ = fetch_issue_body(args.issue_body_file)
    if issue_body:
        scope_texts["Issue#19 正文"] = issue_body
    print("[判据 1n] 同源范围断言穷举（全部登记文件 + PR#18 正文 + Issue#19）")
    check_scope_assertions(scope_texts)
    print("[判据 1m] 完备性断言守卫（必须落到具体文件/位置，且清单与仓内事实相符）")
    check_completeness_claims(scope_texts)
    print("[判据 1o] CI 覆盖口径一致性（对照当前候选 workflow 的实际 `-p` 模式）")
    check_ci_coverage_consistency()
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
