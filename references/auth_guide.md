# Codeforces API 认证指南

> `user.friends` 和 `group.isManager` 两个端点需要认证。其余 16 个公开端点无需认证。
> 认证脚本 `scripts/cf_api.py` 已经封装了下面所有步骤，本文档解释其原理。

## 一、获取 API Key

1. 登录 Codeforces，访问 https://codeforces.com/settings/api
2. 点击 **"Generate"** 按钮
3. 获取两个值：
   - **key** — 公开标识符（如 `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`）
   - **secret** — 签名密钥（如 `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb`）
4. **secret 必须妥善保管**，不要写入任何文件或提交到 git

## 二、apiSig 计算流程（6 步）

### Step 1: 生成随机前缀 rand
- 随机生成 **6 个字符**，范围 `a-zA-Z0-9`
- 用途：防止重放攻击

### Step 2: 获取当前 Unix 时间戳 time
- 精度为**秒**
- `time = int(time.time())`
- 必须实时获取，不能硬编码

### Step 3: 收集并排序参数
1. 收集所有请求参数，额外加入 `apiKey={key}` 和 `time={time}`
2. 按参数 key 的**字典序（lexicographic）**升序排序
3. key 相同时按 value 排序

### Step 4: 拼接参数字符串
- 格式：`key1=value1&key2=value2&...`
- **不要**在末尾加 `&`，**不要**对参数做 URL encode

### Step 5: 构造签名字符串
```
{rand}/{methodName}?{sortedParams}#{secret}
```
其中 `methodName` 如 `user.friends`

### Step 6: 计算 apiSig
```
apiSig = rand + sha512Hex(签名字符串)
```

## 三、完整示例

假设：
- `key = "a1b2c3d4e5f6..."`
- `secret = "x1y2z3w4v5u6..."`
- 调用 `user.friends`，参数 `onlyOnline=true`

```
rand = "abc123"
time = 1783932682

参数列表（含 apiKey、time）:
  apiKey = a1b2c3d4e5f6...
  onlyOnline = true
  time = 1783932682

排序后: apiKey, onlyOnline, time

参数字符串:
  "apiKey=a1b2c3d4e5f6...&onlyOnline=true&time=1783932682"

签名字符串:
  "abc123/user.friends?apiKey=a1b2c3d4e5f6...&onlyOnline=true&time=1783932682#x1y2z3w4v5u6..."

计算结果:
  sha512Hex = "05e8f2a3..."
  apiSig = "abc12305e8f2a3..."
```

最终请求 URL：
```
https://codeforces.com/api/user.friends?onlyOnline=true&apiKey=xxx&time=1783932682&apiSig=abc12305e8f2a3...
```

## 四、时间窗口限制

- Codeforces 服务器检查 `time` 参数与服务器当前时间的差值
- **超过 5 分钟**（300 秒）则拒绝请求，返回 `FAILED`
- 因此签名脚本必须**每次请求实时**获取时间戳

## 五、安全建议

| 原则 | 说明 |
|---|---|
| **secret 不入文件** | 通过 CLI `--key` `--secret` 临时传入，不写 `.env`、不存 `.py` |
| **.gitignore 已配置** | `*.secret`、`*.key`、`.env` 均已忽略 |
| **每次临时提供** | WorkBuddy 每次调用 `cf_api.py` 时询问用户提供 key 和 secret |
| **不在日志/输出中暴露** | secret 绝不出现在任何输出中 |
| **HTTPS 传输** | 所有请求走 HTTPS，中间人无法获取参数 |
