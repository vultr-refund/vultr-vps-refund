#!/usr/bin/env python3
"""检查 data/sources.csv 里每条出处还在不在：网址能不能打开、页面里还有没有对应的关键词。

用法：
  python3 check_sources.py          逐条检查，最后汇总
  python3 check_sources.py 3 9      只查第 3、第 9 条

Vultr 的规定会改。关键词找不到，说明那篇文档改过，要重新读一遍原文再用这条说法。只用 Python 自带的库。
"""
import csv, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def fetch(url):
    # 先取 Markdown 版（Vultr 文档网址后面加 .md），失败再取网页
    for u in (url.rstrip('/') + '.md', url):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (check_sources.py)'})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read().decode('utf-8', 'replace')
        except Exception as e:
            err = e
    return getattr(err, 'code', '错误'), ''


def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, 'data', 'sources.csv'), encoding='utf-8')))
    want = set(sys.argv[1:])
    cache, ok, bad = {}, 0, []
    for r in rows:
        if want and r['编号'] not in want:
            continue
        if r['网址'] not in cache:
            cache[r['网址']] = fetch(r['网址'])
        status, text = cache[r['网址']]
        found = r['核对关键词'].lower() in text.lower()
        mark = '对得上' if status == 200 and found else ('关键词没找到' if status == 200 else f'打不开（{status}）')
        print(f"{r['编号']:>2}. {mark}｜{r['说法']}")
        if status == 200 and found:
            ok += 1
        else:
            bad.append(r['编号'])
    print(f"\n共查 {ok + len(bad)} 条：{ok} 条对得上" + (f"，要重新看原文的：第 {'、'.join(bad)} 条" if bad else '，没有要重看的'))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] in ('-h', '--help'):
        print(__doc__)
    else:
        main()
