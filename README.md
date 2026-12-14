# Douyin Xingtu API · 星图达人筛选

Find creators by content and rank by estimated views. 按视频内容找达人，按预期播放量从高到低排列。保留星图 ID，预估值不能保证实际投放效果。

[中文接口说明](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api) · [API reference](https://onefeedapi.com/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api) · [Console](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api)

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

仅显式使用 `--live` 才发起查询。每次运行只取一页，不会自动翻页或重试。上限单位为美元。空结果或部分异常也可能收费，请核对回执。单页样本不能代表全平台。

Each live run creates a new request. Empty pages and some errors can incur charges. Check the receipt before running again. Never share credentials or raw customer records in issues.
