# Codeforces 竞赛编程领域知识

> 使 Skill 超越纯 API 包装，具备竞赛编程领域智能。
> 当用户询问"推荐什么题"、"rating 段位含义"、"标签解释"、"比赛类型区别"时参考本文。

## 一、Rating 分段体系

Codeforces 使用 Elo 变体（similar to Glicko）计算 rating。以下是完整的段位划分：

| 段位 | Rating 范围 | 颜色代码 | 简称 |
|---|---|---|---|
| Newbie | `< 1200` | `#808080` (灰) | NEW |
| Pupil | `1200 – 1399` | `#008000` (绿) | PUP |
| Specialist | `1400 – 1599` | `#03A89E` (青) | SPC |
| Expert | `1600 – 1899` | `#0000FF` (蓝) | EXP |
| Candidate Master | `1900 – 2099` | `#AA00AA` (紫) | CM |
| Master | `2100 – 2299` | `#FF8C00` (橙) | M |
| International Master | `2300 – 2399` | `#FF8C00` (橙) | IM |
| Grandmaster | `2400 – 2599` | `#FF0000` (红) | GM |
| International Grandmaster | `2600 – 2999` | `#FF0000` (红) | IGM |
| Legendary Grandmaster | `≥ 3000` | `#FF0000` + 首字母黑色 | LGM |

> **注意**: 部分颜色代码会在不同名称重复（如 M/IM 都橙色 2100–2399，GM/IGM 都红色 2400–2999）。输出时用 rating 值区分段位。当用户问"橙名是什么段位"时，应回答 2100–2399（包含 Master 和 International Master）。

## 二、题目难度与 Rating 对应

- **题目 rating** ≈ 能稳定 AC 该题的选手 rating（50% 概率 AC）
- **推荐练习范围**: 用户 rating **±200**
  - 例如 rating 1600 的 Expert 适合选 1400–1800 的题目
  - 巩固基础（偏简单）：`用户Rating - 200` 到 `用户Rating - 50`
  - 维持水平（匹配）：`用户Rating - 50` 到 `用户Rating + 50`
  - 挑战提升（偏难）：`用户Rating + 50` 到 `用户Rating + 200`

## 三、标签分类体系（中文解释）

### 算法类
| 标签 | 中文解释 |
|---|---|
| `binary search` | 二分查找/二分答案：在单调区间内折半搜索 |
| `bitmasks` | 位运算/状态压缩：用整数的二进制位表示集合或状态 |
| `brute force` | 暴力枚举：遍历所有可能的解 |
| `constructive algorithms` | 构造算法：根据条件构造一个解（通常无固定模式） |
| `dfs and similar` | 深度优先搜索及其变体（回溯、剪枝、记忆化搜索等） |
| `divide and conquer` | 分治法：将问题分解为子问题，递归求解后合并 |
| `dp` | 动态规划：通过子问题最优解推导全局最优解 |
| `expression parsing` | 表达式解析：解析和求值数学/逻辑表达式 |
| `flows` | 网络流：最大流、最小割、费用流等 |
| `games` | 博弈论：Nim、SG 函数、minimax 等 |
| `greedy` | 贪心算法：每步选当前最优，最终得到全局最优 |
| `implementation` | 实现题：算法简单但代码量较大、细节多 |
| `math` | 数学：数论、组合数学、概率、线性代数等 |
| `meet-in-the-middle` | 折半搜索：将搜索空间分成两半，分别枚举后合并 |
| `probabilities` | 概率/期望：计算概率或期望值 |
| `schedules` | 调度问题：任务调度、资源分配 |
| `shortest paths` | 最短路：Dijkstra、Bellman-Ford、Floyd-Warshall 等 |
| `sortings` | 排序：基于排序的解法，或排序作为关键预处理步骤 |
| `ternary search` | 三分搜索：在凸/凹函数上找极值点 |
| `two pointers` | 双指针：用两个指针在数组上滑动，通常复杂度 O(N) |

### 数据结构类
| 标签 | 中文解释 |
|---|---|
| `data structures` | 通用数据结构（STL、线段树、树状数组、平衡树等） |
| `dsu` | 并查集（Disjoint Set Union）：维护不相交集合的合并与查找 |
| `graphs` | 图论：图的遍历、连通性、环检测、拓扑排序等 |
| `trees` | 树：树的直径、LCA、树 DP、轻重链剖分等 |
| `matrices` | 矩阵：矩阵乘法、快速幂、高斯消元 |
| `strings` | 字符串：KMP、哈希、字典树、后缀数组、Z-algorithm 等 |
| `hashing` | 哈希：字符串哈希、滚动哈希、哈希表 |

### 数学类
| 标签 | 中文解释 |
|---|---|
| `number theory` | 数论：素数筛、gcd/exgcd、逆元、CRT、欧拉函数等 |
| `combinatorics` | 组合数学：排列组合、容斥原理、鸽巢原理、Catalan 数等 |
| `geometry` | 计算几何：点线面、凸包、扫描线、半平面交等 |
| `fft` | 快速傅里叶变换：多项式乘法、大整数乘法、卷积 |
| `chinese remainder theorem` | 中国剩余定理（CRT/EXCRT） |

### 特殊类型
| 标签 | 中文解释 |
|---|---|
| `*special` | 特殊题型标记（包含愚人节玩笑、非标准输入输出、提交答案题等），练习价值相对常规题较低 |
| `interactive` | 交互题：需要通过输入输出和裁判程序交互 |
| `2-sat` | 2-SAT 问题：布尔变量满足性问题 |

## 四、比赛类型

| 比赛类型 | Rating 限制 | 难度定位 |
|---|---|---|
| **Div.1** | rating ≥ 1900 | 高难度，面向 CM 及以上（1900–2099 可二选一报名 Div.1/Div.2；≥2100 强制只能 Div.1） |
| **Div.2** | rating < 2100 | 中等难度，面向 EXP 及以下（1900–2099 可二选一报名 Div.1/Div.2） |
| **Div.3** | rating < 1600 | 较低难度，面向 SPC 及以下 |
| **Div.4** | rating < 1400 | 入门难度，面向 PUP 及以下 |
| **Div.1 + Div.2** | 无限制 | 联合比赛，不同级别不同题 |
| **Educational Round** | 无限制 | 全难度覆盖（简单至极难），面向所有 Rating 开放，赛后 12h 开放 Hack 阶段 |
| **Global Round** | 无限制 | 全球赛，题目质量高 |
| **ICPC-style** | 按队伍 | ICPC 规则（即时反馈） |

## 五、提交状态含义

| 状态 | 缩写 | 含义 |
|---|---|---|
| `OK` | AC | 通过（Accepted） |
| `WRONG_ANSWER` | WA | 答案错误（第几个测试点？看 testset + passedTestCount） |
| `TIME_LIMIT_EXCEEDED` | TLE | 运行超时 |
| `MEMORY_LIMIT_EXCEEDED` | MLE | 内存超限 |
| `RUNTIME_ERROR` | RE | 运行时错误（除零、越界、栈溢出等） |
| `COMPILATION_ERROR` | CE | 编译错误 |
| `CHALLENGED` | — | Hack 成功（比赛中被他人 Hack 掉的提交） |
| `SKIPPED` | — | 被跳过（通常因反作弊查重判定、系统重测覆盖，或因同一题目有更早的 AC 提交而被系统忽略） |
| `REJECTED` | — | 被拒绝（Hack 尝试失败） |
| `PRESENTATION_ERROR` | PE | 格式错误（CF 极少出现） |

## 六、练习推荐策略

### 策略 1：基于 Rating 选难度
- 查用户 rating（`user.info`）
- 用 `problemset.problems` 筛选 rating 在 ±200 范围内的题
- 按 `solvedCount` 排序，选中等通过量的题（100–500 人通过较为均衡）

### 策略 2：基于薄弱标签
- 查用户近期提交（`user.status`）
- 统计失败提交（WA、TLE、RE）对应的题目标签
- 高频失败标签即为薄弱点
- 在 `problemset.problems` 中按该标签筛选

### 策略 3：综合推荐
- 结合 rating 范围和薄弱标签
- 避开 `*special` 标签题（特殊题型，练习价值相对较低）
- 优先选有 tag 的题（无标签题质量参差不齐）
