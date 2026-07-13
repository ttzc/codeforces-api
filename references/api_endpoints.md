# Codeforces API 端点完整文档

> Base URL: `https://codeforces.com/api/{methodName}`
> 返回格式: `{"status": "OK"|"FAILED", "comment": "...", "result": ...}`
> 频率限制: 每 2 秒最多 1 次请求
> 语言参数: 所有端点支持 `?lang=en`（英语）或 `?lang=ru`（俄语），默认英语

---

## Blog 类（2 个）

### blogEntry.comments

获取指定博客的评论列表。

**参数:** `blogEntryId` (int) — 必填，博客条目 ID

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/blogEntry.comments?blogEntryId={id}`

**返回:** `result` 是 Comment 对象数组，含 `id, creationTimeSeconds, commentatorHandle, locale, text, rating, parentCommentId` 等字段。

**示例:**
查询博客 ID 79 的评论：
`https://codeforces.com/api/blogEntry.comments?blogEntryId=79`

---

### blogEntry.view

获取指定博客的完整内容。

**参数:** `blogEntryId` (int) — 必填，博客条目 ID

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/blogEntry.view?blogEntryId={id}`

**返回:** `result` 是 BlogEntry 对象，含 `id, title, content, authorHandle, creationTimeSeconds, allowViewHistory, tags, locale` 等字段。

**示例:**
查看博客 ID 79：
`https://codeforces.com/api/blogEntry.view?blogEntryId=79`

---

## Contest 类（5 个）

### contest.hacks

获取指定比赛中所有 hack 记录。

**参数:** `contestId` (int) — 必填，比赛 ID

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/contest.hacks?contestId={id}`

**返回:** `result` 是 Hack 对象数组，含 `id, creationTimeSeconds, hacker, defender, verdict, problem` 等字段。

**示例:**
查询比赛 566 的 hack 记录：
`https://codeforces.com/api/contest.hacks?contestId=566`

---

### contest.list

获取所有 Codeforces 比赛列表。

**参数:** `gym` (bool) — 可选，设为 `true` 时返回 Gym 比赛

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/contest.list`
`https://codeforces.com/api/contest.list?gym=true`

**返回:** `result` 是 Contest 对象数组，含 `id, name, type, phase, durationSeconds, startTimeSeconds` 等字段。
- `phase`: `BEFORE` / `CODING` / `PENDING_SYSTEM_TEST` / `SYSTEM_TEST` / `FINISHED`

**示例:**
列出所有公开比赛：
`https://codeforces.com/api/contest.list`

---

### contest.ratingChanges

获取指定比赛后的 rating 变化记录。

**参数:** `contestId` (int) — 必填，比赛 ID

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/contest.ratingChanges?contestId={id}`

**返回:** `result` 是 RatingChange 对象数组，含 `contestId, contestName, handle, rank, ratingUpdateTimeSeconds, oldRating, newRating`。

**示例:**
查询比赛 566 的 rating 变化：
`https://codeforces.com/api/contest.ratingChanges?contestId=566`

---

### contest.standings

获取比赛排名表。

**参数:**
- `contestId` (int) — 必填
- `from` (int) — 可选，起始排名（1-indexed）
- `count` (int) — 可选，返回人数
- `handles` (string) — 可选，用分号分隔的指定 handle
- `room` (int) — 可选，指定 room 号
- `showUnofficial` (bool) — 可选，是否包含非正式参与者

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/contest.standings?contestId={id}&from=1&count=10`
`https://codeforces.com/api/contest.standings?contestId={id}&handles=tourist;Petr`

**返回:** `result` 含 `contest, problems, rows` 三个字段。
- `rows`: 每行含 `rank, points, penalty, problemResults`（每题结果含 `points, rejectedAttemptCount, bestSubmissionTimeSeconds`）

**示例:**
查询比赛 2042 前 10 名：
`https://codeforces.com/api/contest.standings?contestId=2042&from=1&count=10`

---

### contest.status

获取指定比赛的所有提交记录。

**参数:**
- `contestId` (int) — 必填
- `handle` (string) — 可选，指定用户
- `from` (int) — 可选，起始位置（1-indexed）
- `count` (int) — 可选，返回条数

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/contest.status?contestId={id}`
`https://codeforces.com/api/contest.status?contestId={id}&handle=tourist`

**返回:** `result` 是 Submission 对象数组，含 `id, contestId, creationTimeSeconds, problem, author, programmingLanguage, verdict, timeConsumedMillis, memoryConsumedBytes`。

**示例:**
查询比赛 2042 中 tourist 的提交：
`https://codeforces.com/api/contest.status?contestId=2042&handle=tourist`

---

## Problemset 类（2 个）

### problemset.problems

获取题库题目（支持按标签筛选）。

**参数:**
- `tags` (string) — 可选，分号分隔的标签列表（如 `dp;math`）
- `problemsetName` (string) — 可选，`acmsguru` 等自定义题库名

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/problemset.problems`
`https://codeforces.com/api/problemset.problems?tags=dp;greedy`

**返回:** `result` 含 `problems` 和 `problemStatistics` 两个数组。
- `problems`: 含 `contestId, index, name, type, rating, tags`
- `problemStatistics`: 含 `contestId, index, solvedCount`

**示例:**
搜索 rating 在 1400–1600 的 DP 题：
`https://codeforces.com/api/problemset.problems?tags=dp`

> **提示**: 标签筛选是 AND 逻辑（必须同时包含所有指定标签），rating 筛选需在本地过滤（API 不支持 rating 范围参数）。

---

### problemset.recentStatus

获取题库中最近的提交记录。

**参数:**
- `count` (int) — 必填，最多 1000
- `problemsetName` (string) — 可选

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/problemset.recentStatus?count=20`

**返回:** `result` 是 Submission 对象数组，格式同 `contest.status`。

---

## User 类（6 个）

### user.info

获取一个或多个用户的详细信息。

**参数:** `handles` (string) — 必填，分号分隔的 handle（如 `tourist;Petr`）

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/user.info?handles=tourist`
`https://codeforces.com/api/user.info?handles=tourist;Petr;neal`

**返回:** `result` 是 User 对象数组，含 `handle, rating, maxRating, rank, maxRank, contribution, friendOfCount, avatar, titlePhoto, registrationTimeSeconds`。

**示例:**
批量查询：
`https://codeforces.com/api/user.info?handles=tourist;Petr`

---

### user.rating

获取指定用户的 rating 变化历史。

**参数:** `handle` (string) — 必填

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/user.rating?handle=tourist`

**返回:** `result` 是 RatingChange 对象数组，含 `contestId, contestName, handle, rank, ratingUpdateTimeSeconds, oldRating, newRating`。

---

### user.status

获取指定用户的提交记录。

**参数:**
- `handle` (string) — 必填
- `from` (int) — 可选，起始位置（1-indexed）
- `count` (int) — 可选，返回条数

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/user.status?handle=tourist`
`https://codeforces.com/api/user.status?handle=tourist&from=1&count=10`

**返回:** `result` 是 Submission 对象数组，格式同 `contest.status`。

---

### user.blogEntries

获取指定用户的博客列表。

**参数:** `handle` (string) — 必填

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/user.blogEntries?handle=tourist`

**返回:** `result` 是 BlogEntry 对象数组（精简版，不含正文），含 `id, title, authorHandle, creationTimeSeconds`。

---

### user.ratedList

获取所有有 rating 的用户列表（按 rating 降序排列）。

**参数:**
- `activeOnly` (bool) — 可选，仅返回近期活跃用户
- `includeRetired` (bool) — 可选，包含退役用户
- `contestId` (int) — 可选，仅包含参加过指定比赛的用户

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/user.ratedList`
`https://codeforces.com/api/user.ratedList?activeOnly=true`

**返回:** `result` 是 User 对象数组，格式同 `user.info`。

---

### user.friends ⚠️ 需要认证

获取当前用户的好友列表。

**参数:** `onlyOnline` (bool) — 可选，仅返回在线好友

**认证:** **是**

**调用方式:**
```bash
python scripts/cf_api.py user.friends --key YOUR_KEY --secret YOUR_SECRET
python scripts/cf_api.py user.friends onlyOnline=true --key YOUR_KEY --secret YOUR_SECRET
```

**返回:** `result` 是字符串数组（好友的 handle 列表）。

---

### group.isManager ⚠️ 需要认证

判断指定用户是否为某个 Codeforces 群组（Group）的管理员。

**参数:**
- `groupCode` (string) — 必填，群组代码
- `handles` (string) — 必填，分号分隔的 handle 列表，最多 10000 个

**认证:** **是**

**调用方式:**
```bash
python scripts/cf_api.py group.isManager groupCode=XYZ handles=alice --key YOUR_KEY --secret YOUR_SECRET
```

**返回:** `result` 是一个 map，key 为 handle 字符串，value 为 boolean（是否为管理员）。

---

## 其他（2 个）

### recentActions

获取 Codeforces 最近动态（博客评论、新帖等）。

**参数:** `maxCount` (int) — 必填，最多 100

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/recentActions?maxCount=20`

**返回:** `result` 是 RecentAction 对象数组，含 `timeSeconds, blogEntry, comment`。

---

### system.status

获取 Codeforces 系统健康状态。

**参数:** 无

**认证:** 否

**URL 模板:**
`https://codeforces.com/api/system.status`

**返回:** `result` 含 `rows` 数组，每行是一个基础设施指标：
- `MQ messages received recently` — MQ 消息队列状态
- `Recently submitted submissions` — 最近 5 分钟提交数
- `Recently judged submissions` — 最近 5 分钟评测数
- `Keeper ping` — 核心服务心跳
- `Problem repository availability` — 题库可用性

---

## 通用说明

- 所有公开端点直接通过 HTTP GET 调用，无需任何额外处理
- 返回 JSON 中 `status=FAILED` 时，`comment` 字段包含错误原因
- 频率限制：公开请求每 2 秒 1 次，认证请求最高每秒 5 次；超频返回 429 或 FAILED
- 批量查询 handle 用分号 `;` 分隔，一次最多查约 10000 个
