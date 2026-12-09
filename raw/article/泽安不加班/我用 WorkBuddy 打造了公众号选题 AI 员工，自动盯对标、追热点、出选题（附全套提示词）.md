泽安 泽安不加班 *2026年10月26日 14:24*

这是「泽安不加班」的第 17 篇原创。

大家好，我是泽安，见字如面~

每天飞书弹出一条简报：三个今天可以写的选题，每个带暂定标题、切入角度、对标出处，还有一行合规风险标注。路上扫一眼，当天文章的方向就定了。

![Image](https://mmbiz.qpic.cn/sz_mmbiz_png/PDQ5TeJGT43Uvj3aSmRZPQkUMibhEZ7ZnhcMUKR5AThImqEMJ8LdQGA70ricPSvbTiaxO3cVWVZtFWSJQnb76GdGy8JrMp7UXC1ntibPOklPUvw/640?wx_fmt=png&from=appmsg&watermark=1&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=0)

在这之前，我做选题是这样的：找热点，刷官媒，翻知乎热榜，再挨个点开五六个对标号看他们发了什么，最后对着空白文档纠结半小时。一天里最清醒的那半小时，全烧在「写什么」上。

后来我用 WorkBuddy 招了一个「选题 AI 员工」。没写代码，也没花钱，只要一个 Skill、一段提示词、一个定时任务。

今天从零带你搭一遍，所有配置直接抄。

## 一、整体思路：四层结构，一小时搞定

动手前先看全局，这个员工一共四层，每一层都有明确的活：

| 层 | 干什么 | 用什么实现 |
| --- | --- | --- |
| 数据情报层 | 两路情报：盯热榜 + 盯对标号 | WorkBuddy 联网 + 对标监控 Skill |
| 加工层 | 过滤噪音、比对已发、合成选题 | 一段过滤规则提示词 |
| 展示层 | 一份单文件简报 | 本地文件夹和单个 HTML 文件 |
| 出口层 | 定时跑 + 推送到飞书 | WorkBuddy 定时任务 |

一次搭好，之后每天它自己跑，你只负责挑。

## 二、情报层：一路盯热榜，一路盯对标号

### 第一路：盯热榜

两路情报里，热榜最容易做——全是公开信息。你只要把需求说清楚：盯什么、多久看一次、收回来的东西先放哪。

这是我的原话：

📌

分析数据 我在运营一个“泽安不加班”的AI测评账号，帮我做一个能每天跟踪 AI 领域内的最新消息 agent，要求：

1. 抓全网关于 AI 的新闻和各大AI公司公告，OpenAI，Anthropic，google，deepseek，kimi，豆包，千问，workbuddy，ima等等
2. 抓各大热榜信息，包括海外和国内的AI，百度热搜，微博热搜，知乎热搜，hacker News，techmeme，量子位，抖音，B站等等
3. 存储到raw下，用当天日期命名
4. 每天自动更新一次

不用你定技术方案，也不用你挑接口，提需求就行，它还会告诉你哪条通、哪条不通。

![Image](https://mmbiz.qpic.cn/mmbiz_png/PDQ5TeJGT41iaAicWs2icI8W27C3zCr8NfoS0ib1iaHSmmDPO7YPsq9QGVSbVXhsSXxjEPPKXl4g3WKZCVqbmbwibEicHEibayLkTxWXnJYxG0mwaTc/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=1)

打开本地文件看看结果：

![Image](https://mmbiz.qpic.cn/mmbiz_png/PDQ5TeJGT40MfEFPxu4UIV7O69knlkuLTWgovJSIRIVR7NJKlHQicLIOiaicbK6rpTSDyxDMzDdwlKVEdyn4SUn1AwR9nDjF3LoGOO0X4fLh3c/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=2)

知乎有登录墙没读到，其余全部成功，而且已经挂着我「AI 办公效率、职场人」的定位做了三类分级。

### 第二路：盯对标账号

做内容，绕不开对标。

说实话，之前我是在自己的关注列表里翻，看到合适的就转发到自己群里，再补一段提示词让它分析——又麻烦，又容易出错。

所以在做账号运营的过程中，我把对标监控做成了一个 Skill：做一次，以后全部复用。

建它也不用写代码，大白话就行。

```swift
帮我创建一个 skill，叫 account-monitoring-ingest，里面放 SKILL.md：frontmatter 只写三行name: account-monitoring-ingest；description: 通过第三方数据服务收录对标账号的公开文章，原文存 raw/articles/，阅读、点赞、转发、收藏等数据按时间批次存 raw/data/，只做收录不做分析；agent_created: true（有了它以后 AI 才能帮你改删）。
正文写这几条规则：1、动手前先读知识库的 AGENTS.md 和 wiki/accounts/监控名单.md，只采优先级 A 的账号，不擅自增删名单2、API Key 只从环境变量 DATA_API_KEY 读，缺失就停下提示我配置，不写进任何文件3、按来源链接去重，原文只新增到 raw/articles/，禁止改删已有文件4、指标是快照制，每次在 raw/data/ 新建「日期-时间」目录，只建新不覆盖，拿不到的字段标「接口未提供」，不许填 05、跑完只向 log.md 追加一条记录；这类接口按次扣费，只在我明确说「跑一次」时才发请求，扣费如实汇报写完后把 SKILL.md 给我看一眼确认，再用 skill-creator 校验一遍，
```

别被 Skill 这个词吓到，它没你想的那么难——把想法告诉 AI，它就能建出来。

![Image](https://mmbiz.qpic.cn/sz_mmbiz_png/PDQ5TeJGT40Qy6oQPf22xbB9NsIQ2dbgfaDxreXThVmGpkZtEPUL6o4eF61octXk96SNIUx4RFlZMw72v5mgZhib7M2UNH1PVB0JO22Uq51M/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=3)

建完我说一句「跑一次」，它自己就动了：

![Image](https://mmbiz.qpic.cn/sz_mmbiz_png/PDQ5TeJGT40LZXrcVQQ6kJlb2Sd4rKVIf6ZaRiaFytSsr6vU2VtQwYibmp0ibCl1qQDwRFdYlIIFjfGSARCacf4PmczX3MeZ7RUoAPaWKCV39c/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=4)

一次跑通：12 篇文章进库，值得关注的号、商单判断、新模型发布都分好了类，还跟我本地稿子做了对照。花了 1.92 元，平均一篇 0.16 元。这活低频，一周跑一次就够。

## 三、加工层：一段过滤规则，决定它是玩具还是工具

情报有了，直接让 AI 出选题？我第一次就是这么干的，结果它拉回五十多条热点，简报一半是娱乐八卦——技术上全对，业务上全是噪音。

![Image](https://mmbiz.qpic.cn/mmbiz_png/PDQ5TeJGT43PlOE3TicyDaYEYyAQstqcKUfnaSI0Hvx2ibdwtdYsOQHIGrtyO2RDs3JynnXAtJbl5tMnSKeiaMGE0n9aMGr0E9y5z8xqX8zQA0/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=5)

所以我补了一段加工规则，跟岗位说明书写在一起：

```
你是我「泽安不加班」公众号的选题助理。
账号定位：帮不想学技术的普通职场人用 AI 办公提效，非开发者视角。

【数据源，按路径直接读，不要重复去取】
1、热榜情报：C:\OPC\公号\raw\inbox\热榜情报-当天日期.md
   （每天 8 点自动生成，含国内外热榜 + 厂商动态，已做 🔴🟡⚪ 分级，优先读 🔴 和厂商动态节；当天文件不存在就停在汇报里说明，不要自己去查）
2、对标监控产出：C:\OPC\公号\raw\data\对标账号\ 下最新时间戳批次里的「对标账号.md」
3、对标原文细节：C:\OPC\公号\raw\articles\（按账号名搜 frontmatter 定位）
4、已发记录（查重必读）：C:\OPC\公号\raw\data\自己账号\ 最新批次 TSV + C:\OPC\公号\wiki\writing\文章互动率基准.md
5、选题库：C:\OPC\公号\wiki\topics\（已规划未写的方向优先接上，不另起炉灶）

【任务】挑出 3 个今天可以写的选题（素材撑不住就只给 2 个，不硬凑），每个选题必须包含：
- 暂定标题（带教程或实测信号，不出现厂商名，中文不用英文标点）
- 一句话切入角度
- 对标出处（对标号哪篇 + 它的阅读数据，或热榜情报第几条）
- 与已发文章的差异化（先查已发记录，写过的角度不重复推）
- 合规风险标注：金融、医疗、境外工具、诱导词（扣 1、发你、私发、一键、链接、发给、私信、加我），命中任何一项必须标出，并给一句替代写法

【过滤规则，不满足直接丢弃】
- 必须能挂上「职场人」「办公」「AI 工具」「AI 新产品发布」至少一个视角
- 纯娱乐、体育赛果、社会奇闻，丢弃
- 只有事件没有讨论空间的，丢弃
- 所有结论注明出处，查不到的标「待核实」，不许编

【输出与存档】
1、单文件简报：C:\OPC\公号\3-内容生产\选题简报\选题简报-当天日期.html
   （自包含样式，手机直接看；开头放「今日最强 1 条」+ 三句推荐理由，再列 3 个选题）
2、原始存档：C:\OPC\公号\raw\inbox\选题简报-当天日期.md（纯文字版，含全部出处链接）
3、在 C:\OPC\公号\log.md 追加一条记录
4、两个文件都只新建，当天已存在就加 -2 后缀，禁止覆盖旧文件
```

加完过滤再跑，五十多条只剩四条，条条能写。

![Image](https://mmbiz.qpic.cn/sz_mmbiz_png/PDQ5TeJGT40Hhiaq3UOl7bSALNIowtlQHA1TfCJuffg9u8oGFW4KMSLgyjTz8UqWcDYy0dhoeXTbGmkpEWKqWPfLI6bD60LMHRQe7RcXu5rc/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=6)

这段规则不是一次写对的，是跑两三次喂出来的，同时也需要持续优化

AI 每次推了不该推的东西，就加一条丢弃规则，几个来回持续折腾下，就稳了。

## 四、展示层：一份单文件简报

简报就落在提示词里写的那个路径下：单文件 HTML，双击就能打开，手机上也能翻。

![Image](https://mmbiz.qpic.cn/mmbiz_png/PDQ5TeJGT4037KMh0rSlQic0ChTHdF1ibhWfbdM3rD4KfYaIuqc6wgvOXSDyHJH1PL9iamBOSlFmaPwM6SlWsTY9eOUgqSDaEBZsKdoG7zIc8I/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=7)

## 五、出口层：定时任务，每天早上推到飞书

这一步我没做任何配置，直接跟 WorkBuddy 说了一句话：

你直接把结果发送到飞书上吧！使用泽安的飞书cli 来发送，并且设置上定时任务

它把定时任务和推送一起配好了。

![Image](https://mmbiz.qpic.cn/sz_mmbiz_png/PDQ5TeJGT40KmbZwK8aknkaGwVjKNM6b0v16ql6ecicAlgQ1EIcicZwk3yLlFicicRq4V2LLrOjJkw56TQEIficSOAkiciaEAqpnKtTEj006N329Is/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=8)

直接在飞书查看结果：

![Image](https://mmbiz.qpic.cn/mmbiz_png/PDQ5TeJGT42CYZ6tqZAe9GoAqZAjIMvXaB5WXX5x0o83hH2HUuZVSkibpLia3gSS5kVX3kq70wV5u3fYzhjuFiaLlD7Gcicle85EQ0nwj8V5hMI/640?wx_fmt=png&from=appmsg&watermark=1#imgIndex=9)

不用去翻设置、找功能，把需求说清楚它就能落地。这大概是 AI 时代最该改的一个习惯：说结果，不说步骤。

## 延伸玩法：换份名单，就是另一个员工

这套四层结构是通用的：情报层换源、加工层换过滤规则，出口不变。

- 行业日报员工：热榜换成行业资讯源，对标号换成行业媒体；
- 竞品监控员工：名单全换竞品账号，盯对手动态；
- 销售情报员工：一路盯客户行业动态，一路整理公司内部资料；
- 股票情报员工：一路盯价格和财报动态，每天早上推到你飞书（只做信息聚合，不构成任何投资建议）。

免责声明：简报中的选题建议由 AI 生成，出处和合规标注仅为参考，最终判断以你自己核实为准。

---

我是泽安，一个专门在真实工作里折腾 AI 工具、努力早点下班的博主。我们下期见～

能看到这里，咱们已经是自己人了。先谢谢你耐心读完！

如果这篇文章哪怕对你只有一丁点帮助，欢迎点赞、在看、转发，给泽安来个三连吧～

想第一时间收到更新，记得给「泽安不加班」加个星标⭐

最后祝咱们这些职场牛马：用好 AI，少走弯路，早点下班～

泽安不加班

邀请你前往腾讯公益一起捐

河南乡村绿叶助学

1人捐赠

AI 工具测评 · 目录