# LEARNINGS.md - 经验教训记录

## [LRN-20260307-001] correction

**Logged**: 2026-03-07T09:37:00Z
**Priority**: high
**Status**: resolved
**Area**: config

### Summary
登录Gmail时没有先查看已配置的凭据，浪费大量时间排查编码问题

### Details
- 用户要求从Gmail下载"电子发票"邮件的XML附件
- 我尝试了多种Python IMAP库和方法解决中文编码问题
- 但实际上TOOLS.md中已经记录了Gmail的应用专用密码配置
- 经过用户提醒才意识到已有配置

### Suggested Action
1. 执行任务前先查看TOOLS.md和MEMORY.md中的已知配置
2. Gmail IMAP已配置：EMAIL = 'li.lebin@gmail.com', PASSWORD = '应用专用密码'
3. 直接使用已知凭据，避免重复排查已解决的问题

### Metadata
- Source: user_feedback
- Related Files: TOOLS.md
- Tags: gmail, imap, configuration

---

## [LRN-20260308-001] correction

**Logged**: 2026-03-08T09:08:00Z
**Priority**: high
**Status**: resolved
**Area**: workflow

### Summary
安装了 self-improvement 技能但没有真正使用它，用户要求养成主动记录习惯

### Details
- 检查技能发现已安装，但从未主动记录任何教训
- 原因：每次启动是全新状态，忘了"主动复习"和"主动记录"
- 用户明确要求我养成这个习惯

### Suggested Action
1. 每次解决问题后，主动记录到 .learnings/LEARNINGS.md
2. 遇到错误记录到 .learnings/ERRORS.md
3. 用户请求新功能记录到 .learnings/FEATURE_REQUESTS.md
4. 定期回顾之前的教训（每周一次）
5. 有价值的教训提升到 CLAUDE.md、AGENTS.md、SOUL.md 或 TOOLS.md

### Metadata
- Source: user_feedback
- Related Files: skills/self-improving-agent/SKILL.md
- Tags: self-improvement, habit, workflow
- Pattern-Key: workflow.self-improvement-active
- Recurrence-Count: 1
- First-Seen: 2026-03-08
