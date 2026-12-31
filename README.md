# 点线面 · 从需求到产品功能

一套面向运营同事的 60 分钟实践课。跟着一笔虚构的会员积分申领，学会把一句想法拆成用户旅程、团队待办和能复测的验收标准。使用普通 AI 对话工具即可跟练，无需编程经验。

**[下载完整培训包](https://github.com/yesaze2077/need-to-feature/releases/download/v1.0.0/workshop.zip)**　·　[只拿学员工具](https://github.com/yesaze2077/need-to-feature/releases/download/v1.0.0/learners.zip)　·　[下载集合 Skill](https://github.com/yesaze2077/need-to-feature/releases/download/v1.0.0/need-to-feature.zip)

![点线面 · 从需求到产品功能](course/slides/01.jpg)

## 先读一张图

“做一封积分到账邮件”是运营提出的想法。会员关心的是“上次申领的那笔，到底加了多少分？”从这句话出发，就能找到需要交付的结果。

- **点**　说清谁在什么场景遇到了什么困难，以及本人怎样确认问题已经解决。
- **线**　让每个用户触点占一列，顺着表头走到终点，标明跳过、等待、失败和恢复的路径。
- **面**　沿每个触点向下看策略、内容、产品、数据、技术。把具体待办写在交叉处，按实际需要增减行列。

![申领 017 的旅程与待办矩阵](course/slides/13.jpg)

选中「登录账户 × 产品」这一格。假如登录成功却回到账户首页，会员依然找不到那笔积分。把标准写得更具体，同事就能独立验证。

> 未登录的会员点击回执中的“查看我的积分”，登录后应直接看到本人申领 017 新增的 320 积分。已登录会员跳过登录，直达同一笔明细。

[查看矩阵读法](skill/need-to-feature/references/matrix.md)　·　[阅读完整案例](skill/need-to-feature/references/edm.md)　·　[查看一页 PRD](skill/need-to-feature/references/one-page.md)　·　[下载 Excel 练习表](https://github.com/yesaze2077/need-to-feature/releases/download/v1.0.0/matrix.xlsx)

## 逐章阅读

点击章名可直接在 GitHub 浏览画面，展开每页下方的讲稿。

| 章节 | 用时 | 本章练习 |
|---|---:|---|
| [1　用点线面拆解需求](course/01-method.md) | 20 分钟 | 从用户原话画出旅程，把支持条件放进矩阵 |
| [2　开发会员积分到账通知](course/02-example.md) | 27 分钟 | 把一格待办交给团队，验证数字能否对上、点开能否找到 |
| [3　用矩阵完成任务交接](course/03-practice.md) | 13 分钟 | 写两格待办，互相找一个反例，改出一条验收标准 |

## 如何上手

**讲师**　解压完整培训包后先读「先读我.md」。用浏览器打开课件，按方向键翻页，G 打开目录，N 在当前屏幕显示备注，F 切换全屏。也可单独下载 [互动课件 HTML](https://github.com/yesaze2077/need-to-feature/releases/download/v1.0.0/workshop.html)、[PowerPoint](https://github.com/yesaze2077/need-to-feature/releases/download/v1.0.0/slides.pptx)、[投影 PDF](https://github.com/yesaze2077/need-to-feature/releases/download/v1.0.0/slides.pdf) 或 [逐页讲稿](https://github.com/yesaze2077/need-to-feature/releases/download/v1.0.0/speaker-notes.pdf)。PowerPoint 是整页图像版，讲师备注可编辑。

**学员**　从课堂的“填矩阵”导出 TXT，或填写 Excel。解压学员包，打开「需求工具箱.html」，选择“导入课堂记录”。切换到 03 写需求、06 分工或 07 验收，按需带入记录，复制指令给常用 AI 工具。也可直接使用[普通对话版](skill/need-to-feature/references/chat.md)。

**Skill 用户**　将 [need-to-feature](skill/need-to-feature) 整个目录放进支持 Skill 的项目技能目录，保留目录结构。也可让支持读取文件的 AI 直接参考 [SKILL.md](skill/need-to-feature/SKILL.md)。可以这样开始。

> 用 $need-to-feature 帮我梳理“取消补货提醒后仍收到通知”。把用户的触点排成列，按需要增加支撑面。选一格写明负责人、交付物、依赖和验收标准。缺少证据的地方保留待确认。

## 八个阶段的交付物

| 识别问题 | 设计方案 | 协同开发 | 验证结果 |
|---|---|---|---|
| [01 调研](skill/need-to-feature/assets/01-discovery.md) | [03 产品需求](skill/need-to-feature/assets/03-prd.md) | [05 评审](skill/need-to-feature/assets/05-review.md) | [07 测试与验收](skill/need-to-feature/assets/07-acceptance.md) |
| [02 点线面矩阵](skill/need-to-feature/assets/02-journey.md) | [04 原型](skill/need-to-feature/assets/04-prototype.md) | [06 分工排期](skill/need-to-feature/assets/06-delivery.md) | [08 上线与复盘](skill/need-to-feature/assets/08-release.md) |

使用仓库源码时，可在本地打开 `course/index.html`，请保留旁边的 `slides` 目录。学员工具在 `learners`。下方是可选的 Markdown 工作簿生成和自测命令，只需要 Python 3。

```sh
python3 -B skill/need-to-feature/scripts/new_workbook.py 我的需求.md --stages 2 3 6 7 --touchpoints 订阅提醒 取消提醒 确认取消
python3 -B skill/need-to-feature/scripts/test_workbook.py
```

## 使用说明

所有会员、订单、编号、积分数值、规则和场景均为教学模拟。示例不接入真实会员系统，不发送邮件。网页支持离线使用，部分练习会保存到本机浏览器。请在刷新前导出答案，共用设备用完后清空练习。给外部 AI 的材料应先去除个人信息、业务机密和密钥。

[查看发行包及校验值](https://github.com/yesaze2077/need-to-feature/releases/tag/v1.0.0)
