# Shortlist Douyin Xingtu creators by followers and CPM

For an outdoor gear campaign, search video content with `query`, then set `followers_min` to 10000 and `cpm_max` to 50. The integrated placement ceiling is in CNY per thousand estimated views. The API budget is in USD.

Across two pages, creator 001 appears twice and creator 002 has no usable CPM. The shortlist contains 001 and 003. Compare expected views with the 30-day median before booking. A forecast is not guaranteed delivery. Allow $0.004 per page.

[douyin/xingtu/creators/search](https://onefeedapi.com/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=douyin-xingtu-api&utm_content=xingtu-shortlist)

## Reproduce a stop and restart

Run from the repository root with Python 3.9+ and the standard library. The first command stops after one step. The second resumes it.

```sh
cd examples/workflow
python3 runner.py --steps 1
python3 runner.py
python3 -m unittest -q
```

Compare the [synthetic responses](responses.json) and [expected CSV](expected.csv). No customer data is included. Local mode never sends requests, even if a key is set.

`~/.onefeedapi-examples/xingtu-shortlist/demo/results.csv`

## Optional paid use

Copy [input.json](input.json) to `my-input.json` in your home folder. Replace the sample values and supply the key through the environment variable `ONEFEED_API_KEY`.

```sh
python3 runner.py --live --input "$HOME/my-input.json" --budget 0.008 --run review01
```

The budget is a cumulative USD ceiling for this run, not the invoice. Successful empty pages may use credits. Failed requests are free. Increase the total with the same run name, input and key to continue. Replace demo in the output path with your run name. Keep state.json private. Resume after interruption with the identical command. Unconfirmed requests reuse the same idempotency key for up to 23 hours. Reconcile older requests before proceeding. Page cursors typically last one hour. Expiration does not restart a paid scan.
