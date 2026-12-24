# 抖音星图达人搜索与 CPM 筛选 · Douyin Xingtu creator search and CPM filters

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

付 2400 元投放费和 300 元授权费，每单贡献 41 元，需要至少 66 单保本。以 11000 次播放为参考，门槛为 0.60%。用[离线脚本](https://github.com/onefeedapi/creator-desk/blob/main/check.py)替换为自己的数据。

A CNY 2,400 placement plus 300 in rights at 41 contribution per order requires 66 orders, or 0.60% of 11,000 views. Recalculate with your own figures in the [offline script](https://github.com/onefeedapi/creator-desk/blob/main/check.py).


### [应该用预估播放量还是近期中位数？](https://onefeedapi.com/zh/answers/douyin-xingtu-api/?utm_source=github&utm_medium=readme&utm_campaign=douyin-xingtu-api)

样例 001 和 003 都有 2.3 万粉丝，CPM 分别为 46 元和 39 元。把上限从 50 降至 40，只剩 003。两者近期播放中位数都是 3100，按预估 4500 安排投放会多算 1400 次。

### [Which view estimate belongs in a campaign plan?](https://onefeedapi.com/answers/douyin-xingtu-api/?utm_source=github&utm_medium=readme&utm_campaign=douyin-xingtu-api)

The sample creators each have 23,000 followers. Lower the CPM ceiling from CNY 50 to 40 and only 003 qualifies at 39. Each median is 3,100 views. Using the 4,500 forecast adds 1,400 views to each plan.

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme_zh&capability=douyin.xingtu.creators.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme_en&capability=douyin.xingtu.creators.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme_en)

<!-- task-install -->

## 达人报价能否覆盖授权费？ · Check the cost of usage rights

[查看技能说明 · Review instructions](https://github.com/onefeedapi/skills/tree/main/xingtu-rate-card)

```sh
npx skills add onefeedapi/skills --skill xingtu-rate-card
```

只用下列报价。预算 5000 元，甲报价 4600 元另收 600 元授权费，乙报价 4900 元含相同授权。列出总成本和预算余额。

Compare equal rights within a CNY 5,000 budget. A charges 4,600 plus 600 for rights. B includes rights at 4,900. A exceeds budget by 200 and B leaves 100.

<details>
<summary>其他任务 · Choose one command</summary>

[抖音星图达人粉丝画像匹配 · xingtu-audience-fit](https://github.com/onefeedapi/skills/tree/main/xingtu-audience-fit)

`npx skills add onefeedapi/skills --skill xingtu-audience-fit`

[抖音星图达人内容匹配 · xingtu-content-fit](https://github.com/onefeedapi/skills/tree/main/xingtu-content-fit)

`npx skills add onefeedapi/skills --skill xingtu-content-fit`

[星图达人关键词与商单匹配 · xingtu-brief-vocabulary](https://github.com/onefeedapi/skills/tree/main/xingtu-brief-vocabulary)

`npx skills add onefeedapi/skills --skill xingtu-brief-vocabulary`

[抖音星图带货表现解读 · xingtu-commerce-report](https://github.com/onefeedapi/skills/tree/main/xingtu-commerce-report)

`npx skills add onefeedapi/skills --skill xingtu-commerce-report`

[抖音星图视频完播率复盘 · xingtu-completion-audit](https://github.com/onefeedapi/skills/tree/main/xingtu-completion-audit)

`npx skills add onefeedapi/skills --skill xingtu-completion-audit`

[星图投放保本测算 · sponsor-break-even](https://github.com/onefeedapi/creator-desk/tree/main/sponsor-break-even)

`npx skills add onefeedapi/creator-desk --skill sponsor-break-even`

</details>

<!-- /task-install -->

## [按粉丝数和预期 CPM 筛选抖音星图达人](examples/workflow/README.zh-CN.md)

[Shortlist Douyin Xingtu creators by followers and CPM](examples/workflow/README.md) · [CSV](examples/workflow/expected.csv)

离线示例，无需密钥。Run offline with Python 3.9+.

```sh
python3 examples/workflow/runner.py
```

Find creators by content and rank by estimated views. 按视频内容找达人，按预期播放量从高到低排列。保留星图 ID，预估值不能保证实际投放效果。

[中文接口说明](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api) · [API reference](https://onefeedapi.com/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api)

## 抖音星图达人搜索 · Find creators by topic

找做徒步测评的创作者，先按内容搜“户外 徒步”。如果结果为空，先保留“徒步”一个词，再逐步加粉丝量条件。已知昵称时用 `nickname`。空结果和请求失败要分开处理，检查费用后再决定是否重试。

Use content search for a topic and nickname search for a known account. Start with one page, review relevance and only then narrow the follower range. Each new search can incur a charge.

API 参数示例 · Example parameters for `douyin.xingtu.creators.search`

```json
{
  "query": "户外 徒步",
  "search_type": "content"
}
```

[操作说明 · Guide](https://onefeedapi.com/zh/answers/douyin-xingtu-api/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme)

## 本地运行 · Offline demo

Python 3.9+ · No key or installation required. All demo records are synthetic.

```sh
git clone https://github.com/onefeedapi/douyin-xingtu-api.git
cd douyin-xingtu-api
python3 report.py
python3 -m unittest
```

<details><summary>示例输出 · Sample output</summary>

```json
{
  "source": "demo",
  "items_received": 2,
  "report": [
    {
      "creator": "002",
      "name": "示例乙",
      "followers": null,
      "expected_views": 1500
    },
    {
      "creator": "001",
      "name": "示例甲",
      "followers": null,
      "expected_views": null
    }
  ],
  "has_more": false,
  "billing": null
}
```
</details>

Use `python3 report.py --input private/page.json` to analyze a saved OneFeedAPI page locally. Keep customer data outside version control. Missing values remain unknown.

## 实时查询 · One paid page

`GET /v1/douyin/xingtu/creators/search` · `douyin.xingtu.creators.search`

```json
{
  "query": "新能源汽车 测评",
  "search_type": "content"
}
```

Install the [Python SDK](https://github.com/onefeedapi/onefeedapi-python) and set ONEFEED_API_KEY in your local secret manager. Check [current pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api) first. Replace the example input with a public search term.

```sh
python3 -m pip install onefeedapi
python3 report.py --live "新能源汽车 测评" --max-price 0.004
```

仅显式使用 `--live` 才发起查询。每次运行只取一页，不会自动翻页或重试。上限单位为美元。失败请求不扣费，成功返回空列表可能计费，请核对回执。单页样本不能代表全平台。

Each live run creates a new request. Successful empty pages may use credits. Failed requests are free. Check the receipt before running again. Never share credentials or raw customer records in issues.

**[抖音星图达人搜索与筛选](https://onefeedapi.com/zh/answers/douyin-xingtu-api/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=field_note)**

找户外测评作者时，先按内容搜「徒步装备」，再单独收窄粉丝区间。保存星图编号，避免把同名账号合并。

Use creator IDs to distinguish namesakes when comparing filtered results.

## [星图达人报价](https://onefeedapi.com/zh/answers/douyin-xingtu-api/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=xingtu-rate-card) · [Xingtu rate cards](https://onefeedapi.com/answers/douyin-xingtu-api/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=xingtu-rate-card)

示例 · 预算 5000 元，图文报价 3200 元，视频 5400 元。若需求限定视频，差额是 400 元，不能用图文低价判定符合预算。

Example · For a video brief with a CNY 5,000 cap, a 5,400 video quote is 400 over budget even when the same creator offers a 3,200 photo post.

[查看技能 · Review skill](https://github.com/onefeedapi/skills/tree/main/xingtu-rate-card/SKILL.md)

`npx skills add onefeedapi/skills --skill xingtu-rate-card`
