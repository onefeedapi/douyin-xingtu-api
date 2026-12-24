# 抖音星图达人搜索与 CPM 筛选 · Douyin Xingtu creator search and CPM filters

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

付 2400 元投放费和 300 元授权费，每单贡献 41 元，需要至少 66 单保本。以 11000 次播放为参考，门槛为 0.60%。用[离线脚本](https://github.com/onefeedapi/creator-desk/blob/main/check.py)替换为自己的数据。

A CNY 2,400 placement plus 300 in rights at 41 contribution per order requires 66 orders, or 0.60% of 11,000 views. Recalculate with your own figures in the [offline script](https://github.com/onefeedapi/creator-desk/blob/main/check.py).


### [应该用预估播放量还是近期中位数？](https://onefeedapi.com/zh/answers/douyin-xingtu-api/?utm_source=github&utm_medium=readme&utm_campaign=douyin-xingtu-api)

样例 001 和 003 都有 2.3 万粉丝，CPM 分别为 46 元和 39 元。把上限从 50 降至 40，只剩 003。两者近期播放中位数都是 3100，按预估 4500 安排投放会多算 1400 次。

### [Which view estimate belongs in a campaign plan?](https://onefeedapi.com/answers/douyin-xingtu-api/?utm_source=github&utm_medium=readme&utm_campaign=douyin-xingtu-api)

The sample creators each have 23,000 followers. Lower the CPM ceiling from CNY 50 to 40 and only 003 qualifies at 39. Each median is 3,100 views. Using the 4,500 forecast adds 1,400 views to each plan.

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme_zh&capability=douyin.xingtu.creators.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme_en&capability=douyin.xingtu.creators.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=readme_en)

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
