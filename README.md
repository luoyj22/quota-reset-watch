# 额度重置雷达 · Quota Reset Watch

在官方额外重置前提醒你安排剩余额度。支持 GPT/Codex、Gemini App/Pro 和 Antigravity 内的 Gemini。中文 Codex Skill。

**默认每小时检查 · 有变化立即微信提醒 · 每晚 20:00 报平安**

## 复制给桌面 Codex

```text
请用 $skill-installer 从 https://github.com/luoyj22/quota-reset-watch/tree/main/skills/quota-reset-watch 安装 quota-reset-watch。先阅读 SKILL.md 和 references/setup.md，检查联网、定时任务和微信桌面控制能力。指导我建群，核对唯一的微信群「Ai通知」。我授权仅向该群发一条安装测试和后续额度提醒，确认仅我一人时在每晚日报附上我的 Codex 周额度与 Antigravity 各组周额度、5 小时余量和重置倒计时。验证投递后启用默认每小时检查和北京时间每天20:00日报，无变化静默。已有配置先复用，避免重复任务。最后告诉我哪些步骤已验证。
```

也可[下载 Skill 压缩包](https://github.com/luoyj22/quota-reset-watch/releases/latest/download/quota-reset-watch.zip)，把文件交给具备本地文件权限的 Codex，让它解压到 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`），然后执行上面的配置步骤。若未加载，重启 Codex 后发送「使用 $quota-reset-watch 继续安装」。

## 调整检查频率

| 间隔 | 检查时间 | 每天次数 |
| --- | --- | --- |
| 1 小时（默认） | 每个整点 | 24 |
| 30 分钟 | 每小时整点和半点 | 48 |
| 2 小时 | 偶数整点 | 12 |

告诉 Codex「把额度雷达改成每 30 分钟检查一次」「改为每 2 小时检查一次」或「恢复默认每小时检查」。三档都保留每晚 20:00 的一次日报。安装时未指定则默认每小时，升级保留已有选择。

## 手机微信只需准备一次

1. 微信右上角 **＋ → 发起群聊 → 面对面建群**，自行输入四位数字，确认只有自己后点 **进入该群**。不要分享数字。
2. 右上角 **… → 群聊名称**，改成 **Ai通知**，打开 **置顶聊天**。发送「额度提醒」让会话同步。
3. 在电脑微信确认群聊出现，右键检查置顶。已有专用群可直接复用。不同版本入口可能有差异，详见[配置与排错](skills/quota-reset-watch/references/setup.md)。

## 会收到什么

> 有奖励！Codex 将为付费用户自动重置。<br>
> 北京时间今天 15:00 前完成，距截止约 2 小时，剩余额度建议现在用。<br>
> （示例，实际消息附一条公告链接）

没有预告时，每晚只发一条「明天没有官方奖励公告。监控正常，按需使用即可。」附一个查看链接。手动重置券单独提示领取方式和有效期。

## 周额度到期提醒

经授权后，个人单人群每晚多一行，例如「Codex 周额度剩 42%，明早 09:00 重置，约 13 小时，建议今晚优先用。」安装后可直接说“开启个人周额度日报”。支持 Python 3.9+ 读取当前 Codex 线程的近期用量，也可核对已登录的本人用量面板。其他产品需有独立周额度数据。多人群不展示个人用量。脚本仅本地读取，日报内容会交给代理并发送到授权群。

## Antigravity 模型额度

对 Codex 说「开启 Antigravity 个人额度监控，合并进微信日报」。需登录桌面 Antigravity 并允许电脑操作。日报发送前进入[设置 → 模型](https://antigravity.google/docs/settings/)，刷新后按面板分组汇报 Gemini、Claude/GPT 等各组周额度及 5 小时余量。共享限额只列一次，不推算独立 Gemini App 或 Codex 的用量。只在日报和主动查询时查看，避免每小时切换窗口。

## 运行条件

需要能联网检索、运行本地定时任务并操作微信的桌面代理。普通网页聊天仅能阅读说明。电脑需在线、微信已登录，界面投递时桌面需解锁。任务可能占用前台并消耗模型额度，默认每天计划检查 24 次。公告可能与重置同时发布，无法保证提前收到。无需提供微信密码、Cookie 或 API 密钥。

[查看运行规则](skills/quota-reset-watch/SKILL.md) · [安装与停用](skills/quota-reset-watch/references/setup.md) · [官方 Skill 安装器](https://github.com/openai/skills/tree/main/skills/.system/skill-installer)
