# Douyin Xingtu creator search and CPM filters

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

A CNY 2,400 placement plus 300 in rights at 41 contribution per order requires 66 orders, or 0.60% of 11,000 views. Recalculate with your own figures in the [offline script](https://github.com/onefeedapi/creator-desk/blob/main/check.py).


### [Which view estimate belongs in a campaign plan?](https://onefeedapi.com/answers/douyin-xingtu-api/?utm_source=github&utm_medium=readme&utm_campaign=douyin-xingtu-api)

The sample creators each have 23,000 followers. Lower the CPM ceiling from CNY 50 to 40 and only 003 qualifies at 39. Each median is 3,100 views. Using the 4,500 forecast adds 1,400 views to each plan.

<!-- task-install -->

## Check the cost of usage rights

[Review instructions](https://github.com/onefeedapi/skills/tree/main/xingtu-rate-card)

```sh
npx skills add onefeedapi/skills --skill xingtu-rate-card
```

Compare equal rights within a CNY 5,000 budget. A charges 4,600 plus 600 for rights. B includes rights at 4,900. A exceeds budget by 200 and B leaves 100.

<details>
<summary>Other tasks — choose one command</summary>

[xingtu-audience-fit](https://github.com/onefeedapi/skills/tree/main/xingtu-audience-fit)

`npx skills add onefeedapi/skills --skill xingtu-audience-fit`

[xingtu-content-fit](https://github.com/onefeedapi/skills/tree/main/xingtu-content-fit)

`npx skills add onefeedapi/skills --skill xingtu-content-fit`

[xingtu-brief-vocabulary](https://github.com/onefeedapi/skills/tree/main/xingtu-brief-vocabulary)

`npx skills add onefeedapi/skills --skill xingtu-brief-vocabulary`

[xingtu-commerce-report](https://github.com/onefeedapi/skills/tree/main/xingtu-commerce-report)

`npx skills add onefeedapi/skills --skill xingtu-commerce-report`

[xingtu-completion-audit](https://github.com/onefeedapi/skills/tree/main/xingtu-completion-audit)

`npx skills add onefeedapi/skills --skill xingtu-completion-audit`

[sponsor-break-even](https://github.com/onefeedapi/creator-desk/tree/main/sponsor-break-even)

`npx skills add onefeedapi/creator-desk --skill sponsor-break-even`

</details>

<!-- /task-install -->

## [Shortlist Douyin Xingtu creators by followers and CPM](examples/workflow/README.md)

For an outdoor gear campaign, search video content with `query`, then set `followers_min` to 10000 and `cpm_max` to 50. The integrated placement ceiling is in CNY per thousand estimated views. The API budget is in USD.

```sh
python3 examples/workflow/runner.py
```

The script searches by content. For a car review shortlist, begin with one topic and narrow it after checking the first page. Creator 002 has 1,500 expected views but no follower count. Leave follower-based ratios blank.

## Try the example and check the result

Run from the repository root.
```sh
python3 report.py
```
First record from the [input fixture](sample.json).
```json
{
  "id": "001",
  "name": "示例甲",
  "ext": {}
}
```
Computed report excerpt
```json
{
  "creator": "002",
  "name": "示例乙",
  "followers": null,
  "expected_views": 1500
}
```

## Endpoint reference

- [Douyin Xingtu creator search](https://onefeedapi.com/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=guide_en&capability=douyin.xingtu.creators.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=guide_en)
