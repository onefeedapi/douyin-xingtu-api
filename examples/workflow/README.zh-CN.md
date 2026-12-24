# 按粉丝数和预期 CPM 筛选抖音星图达人

户外装备品牌想找测评作者，可以先用内容关键词搜索，再要求至少 1 万粉丝、植入视频预期千次播放成本不超过 50 元。把这三个条件分别填入 `query`、`followers_min`、`cpm_max`。CPM 用人民币，接口预算用美元。

两页结果中，001 跨页重复，002 没有可核对的 CPM。最终只留下 001 和 003。筛选后对照预期播放与近 30 天播放中位数，两者相差很大时应再看作品样本。预期值不能当成保量承诺。每页上限 $0.004。

[douyin/xingtu/creators/search](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=xingtu-shortlist)

## 先离线跑一次

在仓库根目录执行，Python 3.9 以上，无第三方依赖。首条命令只跑一步，第二条接着跑。

```sh
cd examples/workflow
python3 runner.py --steps 1
python3 runner.py
python3 -m unittest -q
```

对照 [模拟响应](responses.json) 和 [预期 CSV](expected.csv)。全部为虚构样例，不含客户数据。离线模式即使设置了密钥也不联网。

`~/.onefeedapi-examples/xingtu-shortlist/demo/results.csv`

## 需要真实数据时

以下操作会产生费用。把 [输入样例](input.json) 复制到个人目录的 `my-input.json`，替换成自己的参数。在环境变量 `ONEFEED_API_KEY` 中设置密钥。

```sh
python3 runner.py --live --input "$HOME/my-input.json" --budget 0.008 --run review01
```

同名运行累计按上限分配美元预算，不代表实扣。失败请求不扣费，成功返回空列表可能计费。预算用完后，沿用运行名、输入文件和密钥，提高总预算即可继续。结果和私有进度保存在上面的目录中，子目录名换成运行名。不要分享 state.json。网络中断后用原命令恢复，未确认的请求沿用幂等键，超过 23 小时停止，请先核对账单。 翻页游标通常一小时有效，过期后不会自动从首页重查。
