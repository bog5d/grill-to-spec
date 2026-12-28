# DEV-ENV｜集团统一开发环境配置规范（V1.0）

- 版本：V1.0（2026-12-24）
- 上位约束：`grill-to-spec/SCP-v3.8.md`、`HARNESS.md`、各仓 `AGENTS.md`；权限以 `bog5d/cangjie-gm/config/gm.json` 与授权台账为准
- 适用范围：**集团统一开发环境（Mac mini 等受管设备）上的全部 AI 开发 Agent**
- 状态：**候选规范**。本文正文经独立监理签署并合入 `main` 后生效；未签署前只作参考口径
- 目标一句话：**新 AI 接手、新电脑加入、环境迁移时，能按同一份检查清单自动发现 → 校验 → 按授权补齐 → 回写状态，不需 Owner 逐个搬运指令**

---

## 1. 目标及验收（用户能看见什么）

1. 新设备接入后，**一次安装**即可让受支持 Agent 获得命令输出压缩能力；无需逐个 AI 手工配置。
2. 环境检查是**一条命令**可重复执行的确定性检查，输出**逐 Agent 的真接入状态**，不含"配置文件存在即算成功"。
3. 缺失项在**既有授权范围内自动补齐**；超授权项只登记**最小授权内容**，不无限等待。
4. 节省效果有**可核实的统计**回写权威仓库，使 ChatGPT / Dot / 其他授权 AI 可读取。
5. **口径铁律**：命令输出压缩率 **≠** 实际总 Token 节省率 **≠** 费用节省率。三者必须分列，报告不得混用、不得互相冒充。

---

## 2. 术语与四态标记（禁止虚报成功）

| 标记 | 含义 | 判定依据 |
|---|---|---|
| `SUPPORTED` | 官方有接入通道，且**本机实测真实生效** | 有官方通道 + 新会话实测输出形态变化 + `rtk gain` 命令分布出现对应条目 |
| `CHANNEL_ONLY` | 官方有通道，但**本机未验证** | 官方 `rtk init` 支持该 agent，尚未在本机跑通实测 |
| `UNSUPPORTED` | 官方**无**接入通道 | 不在 `rtk init --agent` 枚举内，且无等价官方选项 |
| `UNKNOWN` | 状态不明或证据不足 | 缺证据即 `UNKNOWN`，**不得写 PASS** |

★ **配置文件存在 ≠ 已接入**。唯一有效判据见 §7 的真实运行验证。

---

## 3. 标准工具清单及版本要求

### 3.1 基础组件

| 组件 | 版本要求 | 官方来源 | 本机实测（2026-12-24） |
|---|---|---|---|
| RTK | `>= 0.40.0`（低于此版本 `rtk bypass` 等能力不可假定存在） | `https://github.com/rtk-ai/rtk`（default branch = `develop`） | `0.40.0`，`/Users/mac/.local/bin/rtk`，Mach-O arm64，7,664,000 B |
| Python | 随设备基线，不单独约束 | 设备管理基线 | 3.11 / 3.13 均在用（CI 双腿） |
| Git | 随设备基线 | 设备管理基线 | 以 `git --version` 实测为准 |

### 3.2 受管 Agent 清单（接入状态见 §8）

`hermes`｜`claude`（Claude Code）｜`cursor-agent`｜`codex`｜`pi`｜`mmx`｜`gemini`｜`kimi`｜`mcporter`｜`opencode`｜`dsh`｜其他实际存在的 Agent

★ 清单以**设备实况**为准，不以本文为准；新增 Agent 须按 §9 走增量检查。

### 3.3 支持的操作系统与设备

- 官方支持：macOS、Linux（Homebrew）；Windows（winget）；Linux/macOS/WSL/Git Bash（install.sh）。
- 本规范当前覆盖：**Mac mini 单设备基线**（`/dev/disk3s1s1` 228Gi，2026-12-24 实测 12Gi 已用 / 26Gi 可用 / 31%；RAM 16GB）。
- ★ 新设备必须**先记录磁盘与内存基线**，再安装；磁盘余量低于阈值时按既有磁盘治理规范处置（见 §6.4）。

---

## 4. 官方安装来源（唯一合法来源）

| 方式 | 命令 | 备注 |
|---|---|---|
| Homebrew（官方推荐） | `brew install rtk` | 首选；便于升级与卸载 |
| install.sh | `curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/refs/heads/master/install.sh \| sh` | ★ 官方 README 用 `master`，而仓库 default branch 是 `develop` ⇒ **两处分支名不一致**（实测 `master` 与 `develop` 下 `install.sh` 均存在，大小同为 7412 B）⇒ 安装前须确认实际取到的文件非空且可执行 |
| winget（Windows） | `winget install rtk-ai.rtk` | 本规范当前不覆盖 |

★ **同名项目甄别（官方明示）**：crates.io 存在同名 `rtk`。唯一有效甄别判据：`rtk gain` 必须显示节省仪表盘，而不是 `command not found`。本机 2026-12-24 实测 `rtk gain` 正常显示 ⇒ **为官方正牌**。

★ **安装纪律**：已安装且符合要求 ⇒ **不重复安装**（本机 RTK 0.40.0 已装，本次未重复安装）。安装源变更必须登记（来源、版本、SHA/校验、装法），不得混用多种装法。

---

## 5. 每种 Agent 的配置方式（官方通道）

`rtk init` 的官方参数（`rtk init --help` 实测）：

| Agent | 官方通道 | 产物 | 是否需重启 | 备注 |
|---|---|---|---|---|
| `hermes` | `rtk init -g --agent hermes` | `plugins/rtk-rewrite/__init__.py` + `config.yaml` 的 `plugins.enabled` | ★ **不需重启 agent；但需重启本 profile 的 gateway 才生效**（`hermes_cli/plugins_activation.py` 明示「restart the gateway serving this profile to apply it」） | 只改写 `terminal` 工具的 `command` 参数；`fail-open`；2 秒超时。★ 重启 gateway 会打断在跑的 Agent ⇒ **必须排安全窗口** ⇒ 生效前状态只能是 `CHANNEL_ONLY` |
| `codex` | `rtk init --codex`（**独立选项，非 `--agent` 值**） | `AGENTS.md` + `RTK.md` | **否** | 无 hook，改写走文件约定 |
| `claude`（Claude Code） | `rtk init -g --agent claude` | hook + `RTK.md` + `settings.json` patch + `~/.claude/CLAUDE.md` | **是** | ⚠ `settings.json` 会被 patch ⇒ 须先留底；建议 `--no-patch` 手动接入 |
| `cursor` | `rtk init -g --agent cursor` | Cursor hook | **是** | |
| `opencode` | `rtk init --opencode` | OpenCode plugin | **是** | ⚠ 枚举里无 `opencode`，但有独立开关 |
| `gemini` | `rtk init --gemini` | Gemini CLI 配置 | **是** | |
| `copilot` | `rtk init --copilot` | VS Code + CLI | **是** | |
| `windsurf` / `cline` / `kilocode` / `antigravity` | `rtk init -g --agent <name>` | 对应编辑器配置 | **是** | |
| `pi` / `mmx` / `dsh` / `kimi` / `mcporter` | **无官方通道** | — | — | ⇒ 标记 `UNSUPPORTED`（§9 给出 AGENTS.md 约定的替代路径，但**在实测验证前只能标 `UNKNOWN`**） |

★ `--agent` 合法枚举（0.40.0 实测）：`claude` / `cursor` / `windsurf` / `cline` / `kilocode` / `antigravity` / `hermes`。
★ 其他全局选项：`--auto-patch`（自动改 `settings.json`）、`--no-patch`（跳过，打印人工步骤）、`--dry-run`（**预演，不写任何文件**，配 `-v` 看内容）、`--uninstall`（**回滚**）、`--hook-only`、`--claude-md`、`--ultra-compact`、`--skip-env`。

★ **强制执行顺序**：
1. **先 `--dry-run -v` 预演**（零写入），确认产物清单符合预期；
2. 再执行实际接入；
3. **不重启任何正在施工的 Agent**：需重启的通道一律排到安全窗口；
4. 接入后按 §7 验证真实生效。

---

## 6. 配置检查与缺失补齐机制

### 6.1 确定性检查（一条命令，可重复）

```bash
rtk gain                 # 汇总节省（★ 全局累积口径，含接入前历史；不等于本方案新增）
rtk gain --daily         # 按日
rtk gain --all --format json   # ★ 回写权威仓库的数据源
rtk session              # ★ 近期会话中的真实采用情况（adoption %）
rtk discover             # 未覆盖的节省机会（注意：仅扫 Claude Code）
rtk verify               # ★ hook 完整性 + TOML 过滤器内联测试
RTK_HOOK_AUDIT=1 rtk hook-audit   # ★ hook 改写审计指标
rtk telemetry status     # 遥测同意状态
rtk trust --list         # 受信项目过滤器清单
```

★ **检查必须区分四态**（§2）。凡"配置文件在、但无 `rtk gain` / `rtk session` 对应记录"的 Agent ⇒ 只能标 `UNKNOWN` 或 `CHANNEL_ONLY`，**不得标 `SUPPORTED`**。

### 6.2 缺失补齐规则（授权内自动，授权外登记）

| 情形 | 处置 |
|---|---|
| RTK 未安装 / 版本低于 §3.1 | 在授权内**按官方来源安装**，登记来源与校验 |
| 已有 RTK 且符合要求 | **不重复安装、不升级**，仅登记现状 |
| Agent 有官方通道但未接入 | 授权内执行 `rtk init --dry-run -v` → 实际接入；**需重启的排安全窗口** |
| Agent 无官方通道 | 标 `UNSUPPORTED`；可给出 `AGENTS.md` 约定路径，但**验证前只标 `UNKNOWN`** |
| 缺 `rtk` 二进制 | 插件 `register()` 会跳过注册并告警（fail-open）⇒ 工具调用不受阻，但**压缩能力缺失**，须在状态表中记为 `UNKNOWN` |

### 6.3 不得覆盖既有配置

- Hermes 插件接入为**追加**：`config.yaml` 的 `plugins.enabled` 增加 `rtk-rewrite`，**保留**既有条目（2026-12-24 实测：`trash-rewrite` 保留）。
- 接入前必须留底：`config.yaml` 副本 + `plugins/` 目录清单。
- ★ **同类插件共存**：`trash-rewrite`（处理 `sudo/doas/nohup/time/command/builtin/exec` 前缀）与 `rtk-rewrite`（命令改写）职责不同，**实测可共存**；但新增第二个改写类插件前必须做共存实测。

### 6.4 磁盘与资源治理

| 项 | 2026-12-24 实测 |
|---|---|
| RTK 安装体积 | 7.3 MB（单二进制，零依赖） |
| RTK 数据目录 | `~/Library/Application Support/rtk/` = **10 MB**（`history.db` 10.4 MB + `tee/` 68 KB） |
| Hermes 插件 | `plugins/rtk-rewrite/` = 8 KB |
| 常驻内存 | **0**（RTK 为按需短进程，无常驻守护） |
| 设备磁盘 | 228 Gi 总 / 12 Gi 已用 / **26 Gi 可用**（31%） |

★ `history.db` 随命令量增长 ⇒ 属**持续占用**，须纳入设备磁盘治理巡检；`rtk config` 的 `[tracking] history_days`（默认 90）可作为削减上限。

---

## 7. 真实运行验证方法（不得以配置文件存在代替）

### 7.1 对照测试（原始命令 vs RTK 过滤命令）

★ **必须用同语义命令对比**。反例（真实踩过）：拿 `git status --porcelain`（机器格式）去比 `rtk git status`（人读摘要）⇒ 得到假的"RTK 反而更大 13.6%"。**同语义复测后结论相反**：官方 "Never worse" 承诺成立。

2026-12-24 实测（`/Users/mac/cangjie-gm`，同语义）：

| 命令 | 原始 B | RTK B | 差 |
|---|---|---|---|
| `git status` | 1201 | 828 | **−31.1%** |
| `git status --porcelain` | 729 | 728 | −0.1% |
| `ls -la` | 3253 | 794 | **−75.6%** |
| `git log --oneline -20` | 1830 | 1830 | 0% |
| `find . -maxdepth 1` | 716 | 379 | **−47.1%** |

★ **已知失效模式（必须写入操作规范）**：`rtk curl` 会做 **auto-JSON detection + schema output** ⇒ 需要**完整 JSON 字段**的场景会被失真压缩。
★ **`rtk bypass` 在本机 0.40.0 不可用**（实测 `rtk bypass git status` 返回 `[rtk: No such file or directory (os error 2)]`，0 行）⇒ **需要完整原文时只能改用原生命令**，不得依赖 bypass。

### 7.1.1 ★ 已实测的反例：配置就位 ≠ hook 生效（Hermes，2026-12-24）

Hermes 侧插件已创建且 `config.yaml` 已追加 `plugins.enabled`，**但新会话实测 hook 未生效**，硬证据如下：

| 观察点 | terminal 工具实收 | 手跑 RTK 对照 |
|---|---|---|
| `git status` | **1201 B / 29 行**，含原生段落标题 `Changes not staged for commit:` / `Untracked files:` | `rtk git status` = **828 B / 21 行**，首行 `* branch...origin/branch`、次行 `~ Modified: 8 files` |
| `ls -la` | **3253 B / 57 行**完整长格式（`total 520` + 权限位 + 全部条目） | `rtk ls -la` = **794 B / 54 行**压缩清单 |

★ **独立旁证（不依赖被测对象自述）**：Hermes 自身日志 `~/.hermes/profiles/<profile>/logs/agent.log` 记录该两次调用为
`tool terminal completed (0.12s, 1301 chars)` 与 `(0.06s, 3353 chars)` ⇒ 该长度 = **含 JSON 外壳的原生长度**（1201+约100 / 3253+约100）；
若被改写应为约 928 / 894 字符 ⇒ **证明执行的是原生 `git`/`ls`，不是 RTK**。

★ **根因**：插件**并非热加载** —— `hermes_cli/plugins_activation.py` 明示「Only the saved config changed; **restart the gateway serving this profile to apply it**」。

★ **结论（写入验收纪律）**：
1. Hermes 接入在 gateway 重启前**只能标 `CHANNEL_ONLY`**，**不得标 `SUPPORTED`**；
2. 「插件文件存在 + `config.yaml` 已启用」**不是**接入证据；
3. 每次接入验收都必须跑本节的**新会话实测 + 日志字节旁证**双证。

### 7.1.2 ★ 生效实测结果（2026-12-29，her-m2 profile）

| 命令 | 经 hook | `rtk` 对照组 | 原生基线 |
|---|---|---|---|
| `git status` | **855 B / 22 行**（首行 `* <branch>...origin/<branch>`、次行 `~ Modified: N files`；原生标题全消失） | **855 B / 22 行**（md5 `0ef735137e893518113ad2052e5b1325`） | 1238 B / 30 行（md5 不同） |
| `ls -la` | **794 B / 54 行**（塌缩为纯名称 + `2.4K`/`17.8K`） | **794 B / 54 行**（md5 `8a492d07048c40072d43a4aae7cd06a9`） | 3253 B / 57 行 |

★ **判据强度排序（从硬到软）**：
1. **md5 逐字节相等** —— hook 输出 == 显式 `rtk <cmd>` 对照组，且 ≠ 原生基线（最硬，不依赖行数或形态描述）；
2. **rewriter 反证** —— `rtk rewrite "git status"` → `rtk git status`（rc=3，被插件接受）；`rtk rewrite "/usr/bin/git status"` → **空（rc=1，透传）** ⇒ 原生路径不被改写，排除「碰巧长得很像」；
3. **形态** —— 首行 `* branch` + 次行 `~ Modified: N files`，原生段落标题消失；
4. **统计侧证** —— `rtk gain` 的 `total_commands` / `total_saved` 增量（见 §7.1.3）。

★ **★ `rtk hook-audit` 对 Hermes 插件路径结构性不适用**（实测：`RTK_HOOK_AUDIT=1 rtk hook-audit` 报 `No audit log found`；该日志由 **Claude Code hook** 写入，`pre_tool_call` 插件路径不写它）⇒ ★ **不得把「无 audit log」记为「接入失败」**，也不得声称审计已覆盖 Hermes。

★ **注意 terminal 工具结果不回显 `command` 字段**（只有 `output` / `exit_code` / `error`）⇒ ★ **判据只能是 output 的形态/字节/md5 + `agent.log` 的字符计数**，不能靠「看命令回显」。

### 7.1.3 ★ 归因切分（本方案的真实增量）

| 时点 | `total_commands` | `total_saved`（估算） | 归属 |
|---|---|---|---|
| 接入前基线（2026-12-29 07:37 前） | 10,711 | 170,522,068 | **历史累积**（含 default profile 自 2026-05 起的使用） |
| 接入后（her-m2 生效后） | **10,723（+12）** | **170,526,495（+4,427）** | ★ **本方案可归因增量**（her-m2 profile） |

★ 官方口径：`bytes/4` 估算 ⇒ **百分比可靠、绝对值近似**；**+4,427 是命令输出压缩口径的估算 token，不是总 Token 节省、不是费用节省**。

### 7.2 「是否真的在用 RTK」的判定链（逐 Agent）

1. **新会话实测**：在新起的会话里执行 `git status` / `ls -la`，看输出形态是否变为 RTK 紧凑形态（约 3 行摘要）而非原生全量（20–40 行、含 `Changes not staged for commit:` 等原生标题）。
2. **官方审计**：`RTK_HOOK_AUDIT=1 rtk hook-audit` 有对应条目。★ **对 Hermes `pre_tool_call` 插件路径结构性不适用**（见 §7.1.2）⇒ 该路径以①+③ 两证判定即可。
3. **统计侧证**：`rtk gain --history` / `rtk session` 中出现该 Agent 的命令条目与 adoption 上升。
4. ★ 三者至少**两项一致**才可标 `SUPPORTED`；只有"配置文件存在" ⇒ **不成立**。

---

## 8. 当前设备与 Agent 的实际接入状态（2026-12-24 实测）

**设备**：Mac mini（`/dev/disk3s1s1` 228Gi / 12Gi 已用 / 26Gi 可用；RAM 16GB）
**RTK**：`0.40.0` 已装（`~/.local/bin/rtk`，非 Homebrew 装法）；`rtk gain` 正常 ⇒ 官方正牌
**telemetry**：`consent: never asked` / `enabled: no` / 无 salt 文件 ⇒ **保持关闭，禁止 `rtk telemetry enable`**
**trust**：无受信项目过滤器 ⇒ **保持 fail-closed，禁止对不可信项目 `rtk trust`**
**learn**：未启用（1 session 无 CLI corrections）⇒ 默认不启用

| Agent | 路径/来源 | 官方通道 | 本机接入 | 状态 |
|---|---|---|---|---|
| `hermes`（**default profile**） | `~/.hermes/hermes-agent/.hermes/bin/hermes` | ✔ `--agent hermes` | ★ **早已接入**：`~/.hermes/plugins/rtk-rewrite/`（`__init__.py` 2358 B + `plugin.yaml`，mtime **2026-05-22**）+ `~/.hermes/config.yaml` 的 `plugins.enabled` 已含 `rtk-rewrite`（config mtime 2026-12-19，**非本次新增**） | `SUPPORTED`（有在跑会话与累计统计为证）；★ **本 profile 的 gateway 已加载该插件** |
| `hermes`（**her-m2 profile**） | 同上 | ✔ `--agent hermes` | **本次首次接入并已验证生效**（2026-12-29 07:37 装 → 07:47 `reload-plugins` 零重启重载 → 07:5x 新会话实测生效） | ★ **`SUPPORTED`**（§7.2 三证链：①新会话实测形态+md5 逐字节相等+rewriter 反证 ✔ ③统计侧证 `gain` 命令数 +12 / 节省 +4,427 ✔；②`hook-audit` 对本路径**结构性不适用**） |
| `codex` | `~/.npm-global/bin/codex` | ✔ `--codex`（AGENTS.md 路线，无需重启） | 未接入 | `CHANNEL_ONLY` |
| `claude` | `~/.local/bin/claude` | ✔ `--agent claude` | 未接入（**需重启**） | `CHANNEL_ONLY` |
| `cursor-agent` | `/opt/homebrew/bin/cursor-agent` | ✔ `--agent cursor` | 未接入（**需重启**） | `CHANNEL_ONLY` |
| `mmx` | `~/.npm-global/bin/mmx` | ✘ | — | `UNSUPPORTED` |
| `pi` | `~/.npm-global/bin/pi` | ✘ | — | `UNSUPPORTED` |
| `gemini` | `~/.npm-global/bin/gemini` | ✔ `--gemini`（独立选项） | 未接入（需重启） | `CHANNEL_ONLY` |
| `kimi` | `~/.npm-global/bin/kimi` | ✘ | — | `UNSUPPORTED` |
| `mcporter` | `~/.npm-global/bin/mcporter` | ✘ | — | `UNSUPPORTED` |
| `agent-browser` | `~/.npm-global/bin/agent-browser` | ✘ | — | `UNSUPPORTED` |
| `opencode` | 未安装 | ✔ `--opencode` | 未安装 | `CHANNEL_ONLY` |
| `dsh` | 未安装 | ✘ | — | `UNSUPPORTED` |
| `mcode` | ★ 曾存在于 `~/.npm-global/bin/mcode`（2026-12-24 早间实测可响应），**同日晚间已消失** | ✘ | — | `UNKNOWN`（★ 环境漂移实例，见 §9） |

★ **★ 重要更正（2026-12-29 复核）**：本文件早期版本称「全机没有 `rtk-rewrite`，`rtk discover` 的『Hermes plugin is installed』提示不成立」——**该结论错误**，原因是核查时只扫了 `~/.hermes/profiles/*/plugins/`，**漏了 root home `~/.hermes/plugins/`**。实测 `~/.hermes/plugins/rtk-rewrite/` 存在且 mtime 为 **2026-05-22** ⇒ **default profile 的 Hermes 自 5 月起即已接入 RTK**，`rtk discover` 的提示**属实**，且 `rtk gain` 的累计统计中**很大一部分来自 default profile**（这正是 §10.3 归因边界必须写清的原因）。

★ **插件发现的作用域（务必区分）**：Hermes 插件存在**两个位置** —— root home `~/.hermes/plugins/`（default profile 等共用）与 profile home `~/.hermes/profiles/<profile>/plugins/`（profile 私有）。`herm-2` 这类 served secondary 的 profile，其插件需由 **root gateway** 按 profile scope 发现 ⇒
- 校验是否真接入，必须**同时**查 root home 与该 profile home 两处；
- 启用新插件后，可经 control socket 的 **`reload-plugins`** verb（= `discover_plugins(force=True)`）**强制重发现而无需重启 gateway**：
  ```python
  from gateway.control_socket import reload_gateway_plugins
  reload_gateway_plugins(Path("~/.hermes"), profile_home=Path("~/.hermes/profiles/<profile>"))
  ```
  实测返回 `{"reloaded": true, ..., "plugins": [...含 rtk-rewrite...]}` ⇒ **25 个在跑的 hermes 进程零中断** ★（对比：重启 gateway 会打断在施工的 Agent ⇒ 优先用重载）。
★ **但已打开的会话不会重新注册 `pre_tool_call` 钩子** ⇒ ★ **重载后仍须开新会话才能验证生效**。

★ **官方 0.40.0 子命令（76 个，全量）**：`ls tree read smart git gh glab aws psql pnpm err test json deps env find diff log dotnet docker kubectl summary grep init wget wc gain cc-economics config jest vitest prisma tsc next lint prettier format playwright cargo npm npx curl discover session telemetry learn run proxy pipe trust untrust verify ruff pytest mypy rake rubocop rspec pip go gt golangci-lint gradlew hook-audit rewrite hook help`

★ **统计读数（压缩口径，非费用口径）**：`rtk gain --all --format json` → `total_commands` 10,705→10,706；`total_saved` 170,522,068；`avg_savings_pct` 95.46%；覆盖 39 个自然日（起 2026-09-30）。
★ `rtk session`（last 10）：3 个会话有数据，adoption 22%–23%。
★ `rtk discover`：**仅扫 Claude Code**；Hermes 会话经 `rtk gain` 追踪 ⇒ **不可用 discover 判断 Hermes 覆盖率**。

---

## 9. 新增 AI / 新设备 / 环境迁移的执行流程

1. **发现**：`rtk gain` / `rtk session` / `rtk verify` / `rtk hook-audit` + 设备实况逐 Agent 清点（不得以本文清单为准）。
2. **判定**：按 §2 四态标注；证据不足 ⇒ `UNKNOWN`。
3. **补齐**：仅在既有授权内、按 §4 官方来源补齐；**不重复安装已合规组件**；**不擅自改变已有安全边界**。
4. **验证**：按 §7 做对照测试 + 双证生效检查。
5. **回写**：脱敏汇总统计写入权威仓库固定位置（§10），供授权 AI 读取。
6. **维护**：纳入设备环境检查流程；新增设备或 Agent 时**自动发现 → 检查 → 按授权补齐**，不要求 Owner 反复搬运指令。

★ **环境漂移必须可检出**：2026-12-24 同日内 `mcode` 从"存在且可响应"变为"文件不存在" ⇒ 工具集会随时间变化 ⇒ **设备检查必须是可重复执行的实时动作，不得依赖静态清单**。

---

## 10. 统计与可视化回写（口径纪律）

### 10.1 复用既有基础设施

优先复用 `bog5d/cangjie-gm` 既有发布通道（`scripts/gm_publish_status.py` 的纪律）：
- **只写固定分支** `ops/gtest-status`，**绝不碰 `main`**；
- 固定路径 `EVIDENCE/<scope>/status/latest.json` + 按日 `EVIDENCE/<scope>/status/<YYYY-MM-DD>.json`；
- **口径一致性 fail closed**：多源数据的时间戳差异超阈值 ⇒ 拒绝发布（防"自相矛盾口径 = 虚假进度"）；
- 报告只放**机器可读汇总与证据指针**，不放凭据原文、不放业务正文。

RTK 环境统计落 `EVIDENCE/rtk-env/status/`，**不占用** `gtest-infra` 既有路径。

### 10.2 数据源与字段（官方导出）

`rtk gain --all --format json`：
```
summary: { total_commands, total_input, total_output, total_saved, avg_savings_pct, total_time_ms, avg_time_ms }
daily[]: { date, commands, input_tokens, output_tokens, saved_tokens, ... }
```

### 10.3 ★ 口径红线（报告必须遵守）

| 可报 | 不可报 |
|---|---|
| 命令输出**压缩率**（`avg_savings_pct`） | ❌ "总 Token 节省 95%" |
| 压缩后估算节省量（官方口径：**bytes/4 估算，百分比可靠、绝对值近似**） | ❌ "费用节省 95%" |
| 命令覆盖次数、覆盖命令分布 | ❌ 把 `rtk discover` 结果当 Agent 覆盖率（它只扫 Claude Code） |
| 各设备与 Agent 的**接入状态**（四态） | ❌ 把"配置文件存在"当"已接入" |
| 未覆盖的节省机会（`rtk discover`） | ❌ 把 INCONCLUSIVE / UNKNOWN 记为 PASS |
| `rtk gain` 的**全局累积**读数（口径 = 设备上所有 RTK 使用，含本次接入**之前**的历史使用，如 Claude Code 等既有客户端） | ❌ 把全部节省记为**本方案新增**；❌ 把 `[warn] No hook installed` 状态下的读数当作「本设备 Agent 已接入」的证据 |

---

## 11. 安全例外与回滚

### 11.1 允许例外的唯一场景

| 场景 | 例外 | 条件 |
|---|---|---|
| 需要完整 JSON / 原始响应 | 改用**原生命令**（本机 `rtk bypass` 不可用） | 记录在操作规范；不得改 `rtk curl` 行为 |
| 需要完整 git 明细（脏树、逐文件状态） | 改用原生 `git status --porcelain` 等 | 同上 |
| 某 Agent 改写后行为异常 | 对该 Agent 单独禁用改写 | 不影响其他 Agent |

### 11.2 禁止项（红线）

1. 禁止启用 **RTK Pro**（企业网关：统一 AI 调用、成本、密钥、个人数据、策略、审计）—— 属外部转发与付费服务，超出授权。
2. 禁止启用 **Pipelines / 外部模型转发**（把重读交给更便宜模型）。
3. 禁止 `rtk telemetry enable`（保持 `never asked`）。
4. 禁止对不可信项目执行 `rtk trust`（项目内 TOML 过滤器可被信任执行）。
5. 禁止默认启用 `rtk learn`（依 Claude Code 错误历史自动改写命令）。
6. 禁止在未留底前执行 `--auto-patch`（会改 `settings.json`）。
7. 禁止把 RTK 接入与 **CI 豁免、门禁放宽、合并授权变更** 混为一谈——RTK 只影响命令输出形态，**不改变任何判定口径**。
8. 禁止在未验证前把任何 Agent 标为 `SUPPORTED`。

### 11.3 回滚

| 层级 | 回滚动作 | 验证 |
|---|---|---|
| Hermes 插件 | `rtk init -g --agent hermes --uninstall`；必要时恢复 `config.yaml` 留底副本 | `plugins.enabled` 无 `rtk-rewrite`；`plugins/rtk-rewrite/` 已移除；工具调用恢复正常形态 |
| 全局 RTK 接入 | `rtk init -g --uninstall` | `rtk init --show` 显示 Hook/RTK.md/CLAUDE.md 均 `not found` |
| RTK 本体 | 按装法卸载（Homebrew `brew uninstall rtk`；install.sh 装法按官方卸载说明） | `command -v rtk` 为空；`~/Library/Application Support/rtk/` 按磁盘治理流程处置 |

★ **回滚必须留证**：操作前留 `config.yaml` 副本 + `plugins/` 清单；操作后回读验证，并在状态表中把该 Agent 改回 `UNKNOWN`（**不是** `UNSUPPORTED`）。

---

## 12. 验收标准（提交独立监理复核）

1. **对照测试**：§7.1 同语义对照实测通过，含压缩率与**信息损失点**（`rtk curl` 的 JSON schema 化）。
2. **逐 Agent 真接入证明**：§7.2 的双证检查留证；不得以配置文件存在为据。
3. **安全审计**：§11.2 全部禁止项逐条确认；`rtk telemetry status` = `enabled: no`；`rtk trust --list` 为空。
4. **资源占用**：§6.4 读数（安装体积、数据目录增长、常驻内存 = 0）留证。
5. **配置差异**：接入前后 `config.yaml` / `plugins/` 差异留证，证明**只增不覆盖**。
6. **回滚**：§11.3 的回滚命令已实跑验证（至少 Hermes 插件层）。
7. **统计与可视化**：§10 的脱敏汇总已回写权威仓库固定位置，可被授权 AI 读取；**口径分列无混用**。
8. ★ **终局口径**：本规范**不以"文件已提交 / 测试通过 / 报告已出"为终局** —— 终局 = 公共配置面真实可用 + 安全能力完整保留 + 独立验收通过 + 真实运行环境验证成功 + 后续设备/Agent 能按本清单自动发现与补齐。

---

## 13. 修订

| 版本 | 日期 | 变更 | 状态 |
|---|---|---|---|
| V1.0 | 2026-12-24 | 首版：基于 RTK 0.40.0 与 Mac mini 实测建立统一环境配置规范 | 待独立监理签署 |

★ 候选 SHA 与签署记录见 `bog5d/cangjie-gm#497` 与本文件所在 PR。
