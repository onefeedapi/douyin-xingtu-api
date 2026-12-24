# 抖音星图达人搜索与 CPM 筛选

[English](README.en.md) · [OneFeedAPI](README.md)

付 2400 元投放费和 300 元授权费，每单贡献 41 元，需要至少 66 单保本。以 11000 次播放为参考，门槛为 0.60%。用[离线脚本](https://github.com/onefeedapi/creator-desk/blob/main/check.py)替换为自己的数据。


### [应该用预估播放量还是近期中位数？](https://onefeedapi.com/zh/answers/douyin-xingtu-api/?utm_source=github&utm_medium=readme&utm_campaign=douyin-xingtu-api)

样例 001 和 003 都有 2.3 万粉丝，CPM 分别为 46 元和 39 元。把上限从 50 降至 40，只剩 003。两者近期播放中位数都是 3100，按预估 4500 安排投放会多算 1400 次。

## [按粉丝数和预期 CPM 筛选抖音星图达人](examples/workflow/README.zh-CN.md)

户外装备品牌想找测评作者，可以先用内容关键词搜索，再要求至少 1 万粉丝、植入视频预期千次播放成本不超过 50 元。把这三个条件分别填入 `query`、`followers_min`、`cpm_max`。CPM 用人民币，接口预算用美元。

```sh
python3 examples/workflow/runner.py
```

脚本用内容匹配查找达人。做汽车测评选人时，先用一个短词看样本，再逐步增加限定。样例 002 的预期播放量为 1,500，粉丝数缺失，不能据此计算粉丝观看率。

## 示例与结果核对

在仓库根目录运行。
```sh
python3 report.py
```
以下是 [样例输入](sample.json) 中的第一条记录。
```json
{
  "id": "001",
  "name": "示例甲",
  "ext": {}
}
```
脚本计算结果节选
```json
{
  "creator": "002",
  "name": "示例乙",
  "followers": null,
  "expected_views": 1500
}
```

## 相关接口与参数

- [抖音星图达人搜索](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=guide_zh&capability=douyin.xingtu.creators.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=guide_zh)
