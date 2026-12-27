# Vultr VPS退款、计费和付款规定出处对照表

**Vultr退款的规定很简单：服务不退款，充进去的余额和送的赠金也不退；要少花钱，只能少充、及时删除不用的服务器。** 付款可以用支付宝、PayPal 或信用卡，信用卡能只绑卡不充钱；还没有账号的先 [注册 Vultr](https://www.vultr.com/?ref=8985760)。下面每一条规定都对过 Vultr 自己的文档，出处网址就在这个仓库的 `data/sources.csv` 里，见[出处对照表](#出处对照表和检查脚本)。

**目录**：[**怎么少花冤枉钱**](#vultr退款推荐先按小时试少充钱) · [能不能退](#vultr能退款吗服务余额赠金都不退) · [停止扣费](#怎么停止扣费关机照样扣删除才停) · [扣错钱提工单](#扣错钱怎么提工单) · [支付宝充值](#vultr支付宝怎么充值) · [关闭账号](#怎么关闭-vultr-账号) · [出处对照表](#出处对照表和检查脚本) · [常见问题](#常见问题)

## Vultr退款推荐：先按小时试、少充钱

**钱退不回来，所以第一台服务器先开小一点的按小时试，合适再长期用；拿不准开哪款就选 1 核 2 GB，每月 $10。** 三款都按小时计费，开错了删掉只付用掉的小时：

> [!TIP]
> **拿不准就选性价比优先的 1 核 2 GB：每月 $10，装宝塔、跑一个网站够用，按小时计费，开错了删掉也就几美分。** 只想试试线路选 1 核 1 GB；要放几个网站选 2 核 4 GB，[领 $300 试用赠金注册](https://www.vultr.com/?ref=9644905-9J)，先用赠金试，新账号 30 天内有效，赠金用不完不退也不能提现。

<!-- 推荐方案三款表：由 businesses/vultr/github/cards.py 生成，改内容改 cards.json -->
<table>
<thead>
<tr><th width="400" align="center">价格优先</th><th width="400" align="center">⭐ 性价比优先 · 推荐</th><th width="400" align="center">配置优先</th></tr>
</thead>
<tbody>
<tr><td align="center">普通型 1 核 1 GB</td><td align="center"><b>普通型 1 核 2 GB</b></td><td align="center">普通型 2 核 4 GB</td></tr>
<tr><td align="center">$5&nbsp;/&nbsp;月</td><td align="center"><b>$10&nbsp;/&nbsp;月</b></td><td align="center">$20&nbsp;/&nbsp;月</td></tr>
<tr><td align="center">1 GB 内存 · 25 GB SSD</td><td align="center"><b>2 GB 内存 · 55 GB SSD</b></td><td align="center">4 GB 内存 · 80 GB SSD</td></tr>
<tr><td align="center">每月 1 TB 流量</td><td align="center"><b>每月 2 TB 流量</b></td><td align="center">每月 3 TB 流量</td></tr>
<tr><td align="center">试线路，用完就删</td><td align="center"><b>装宝塔、跑一个网站</b></td><td align="center">先用赠金试一个月</td></tr>
<tr><td align="center"><a href="https://www.vultr.com/?ref=8985760">注册开通</a></td><td align="center"><b><a href="https://www.vultr.com/?ref=8985760">👉 注册开通</a></b></td><td align="center"><a href="https://www.vultr.com/?ref=9644905-9J">领 $300 赠金开通</a></td></tr>
</tbody>
</table>

价格以 Vultr 购买页为准。充值按要用的金额充：一台 $10 的服务器开一个月就是 $10，先充一两个月的就够。

## Vultr能退款吗：服务、余额、赠金都不退

**不能退。Vultr 的退款规定写的是服务不退款、付过的钱是最终的、余额（credit）不退。** 具体到常见情况：

<table>
<thead>
<tr><th width="320" align="left">情况</th><th width="696" align="left">能不能退</th></tr>
</thead>
<tbody>
<tr><td align="left">充了钱没用完</td><td align="left">不退，留在余额里，以后开服务器继续用</td></tr>
<tr><td align="left">服务器开了几天不想要</td><td align="left">不退已经扣的小时费；删掉以后不再扣</td></tr>
<tr><td align="left">$300 试用赠金没用完</td><td align="left">不退、不能提现，到期作废</td></tr>
<tr><td align="left">加密货币充值</td><td align="left">文档单独写了不退</td></tr>
<tr><td align="left">扣错钱、重复扣款</td><td align="left">属于账单问题，开工单让客服查，见下一节</td></tr>
</tbody>
</table>

## 怎么停止扣费：关机照样扣，删除才停

**关机（Stop）不停止计费，因为 CPU、内存、硬盘、IP 还给你留着；要停止扣费，只能删除（Destroy）服务器。**

<p align="center"><img src="images/stop-billing.svg" width="100%" alt="Vultr 关机、删除、关账号的区别：关机照样扣费，删除才停"></p>
<p align="center">图 1：关机、删除、关账号，钱怎么算</p>

- 按小时计费，最少算 1 小时；普通服务器每月最多算 672 小时，满了这个月就不再加钱。
- 每月 1 日出上个月的账单。删除前先在 Billing 页看 Charges This Month（本月已产生的费用）。
- 服务器以外的东西也要删：快照每 GB 每月 $0.05，保留 IP、块存储也单独计费，不用就一起删掉。
- 删除会把硬盘数据一起删掉，要留的先下载到自己电脑，或者先做快照（快照也收费）。

关机、删除、注销账号的更多细节见 [Vultr 能退款吗](https://www.vultr-cn.com/tuikuan/?f=gh-refund)。

## 扣错钱怎么提工单

**觉得扣错了，先在 Billing 页看账单历史，对清楚是哪台服务器、哪一项；还是不对，开工单（Support → Open Ticket）让客服查。** 账单上意外的费用，常见原因是：还有服务在跑、关机了但没删除、流量超了套餐。

工单用英文写，写清这几样：

```text
Subject: Billing question about invoice <月份>
Hi, I was charged $<金额> on <日期> for <服务器名或 IP>.
I destroyed this server on <日期>, so I believe this charge is incorrect.
Could you please check it? Thank you.
```

- 金额、日期、服务器名在账单详情里都有，可以下载 PDF 或 CSV 版账单附上。
- 客服的回复在后台 Support 的工单列表里看。

## Vultr支付宝怎么充值

**Vultr支付宝充值在 Billing 下的 Make a Payment 里选 Alipay，选好金额点 Pay with Alipay，跳到支付宝付款；充进去的钱同样不退。**

<p align="center"><img src="images/alipay-steps.svg" width="100%" alt="Vultr 支付宝充值 6 步"></p>
<p align="center">图 2：支付宝充值的 6 步</p>

1. 登录后台，点顶栏的组织名，在 Billing 下点 **Make a Payment**。
2. 左边选 **Alipay**。还没有任何付款方式的，先填姓名和账单地址。
3. 选一个金额，或者点 Other 自己填；Other 里默认填的是欠款金额。
4. 提示同意服务条款的就勾上，点 **Pay with Alipay**，登录支付宝付款。
5. 回到后台看账单历史里有没有这笔。

不想先充钱的，可以用信用卡只绑卡：在 Credit Card 里勾“I just want to link my credit card - $0.00 deposit”。绑卡时看到一笔小额扣款，是银行的预授权，过几个工作日自动释放，不是真扣。支付宝付不了、银联卡怎么付，见 [Vultr 怎么用支付宝付款](https://www.vultr-cn.com/zhifubao/?f=gh-refund)。

## 怎么关闭 Vultr 账号

**先把所有服务删掉、结清欠款，再在后台的注销页关闭，或者开工单选 Account Cancellation；关闭以后账号和数据都不能恢复，余额也不退。**

1. 删除所有服务器、快照、保留 IP、块存储。
2. 在 Billing 页确认没有欠款。
3. 打开注销页（Billing 里的账户注销），点 Continue Closing Account，填原因，点 Close Account。
4. 或者开工单，类别选 Account Cancellation。

绑过的卡想删掉：Billing 页里卡片旁边的菜单能删，但账号里只剩一张卡时不让删，要先加一种别的付款方式。我们自己试过，提示是“You cannot remove this payment method without adding another one first.”

## 出处对照表和检查脚本

**下面 17 条是文章里用到的规定和对应的 Vultr 文档，`data/sources.csv` 是同一张表；`check_sources.py` 一条命令就能查这些文档还在不在、说法变没变。**

<table>
<thead>
<tr><th width="70" align="center">编号</th><th width="560" align="left">说法</th><th width="386" align="left">出处</th></tr>
</thead>
<tbody>
<tr><td align="center">1</td><td align="left">服务不退款，付过的钱是最终的，余额和赠金都不退</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/what-is-vultrs-refund-policy">What Is Vultr's Refund Policy?</a></td></tr>
<tr><td align="center">2</td><td align="left">账单问题（比如扣错钱）开工单处理</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/what-is-vultrs-refund-policy">What Is Vultr's Refund Policy?</a></td></tr>
<tr><td align="center">3</td><td align="left">关机（Stop）照样计费，删除（Destroy）才停</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/are-stopped-instances-still-billed-on-vultr">Are Stopped Instances Still Billed on Vultr?</a></td></tr>
<tr><td align="center">4</td><td align="left">按小时计费，最少 1 小时；普通服务器每月最多算 672 小时，GPU 和 VX1 按 730 小时模型</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/how-am-i-billed-for-my-servers">How Am I Billed for My Servers?</a></td></tr>
<tr><td align="center">5</td><td align="left">每月 1 日出上个月的账单</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/how-am-i-billed-for-my-servers">How Am I Billed for My Servers?</a></td></tr>
<tr><td align="center">6</td><td align="left">账单上有没想到的费用：先看账单历史，常见原因是还在跑的服务、关机没删、超流量</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/why-do-i-see-an-unexpected-charge-on-my-invoice">Why Do I See an Unexpected Charge on My Invoice?</a></td></tr>
<tr><td align="center">7</td><td align="left">付款方式：信用卡和借记卡（Visa、Mastercard、美国运通、Discover、JCB）、PayPal、支付宝、银联、加密货币（BitPay）</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/what-payment-methods-do-you-accept">What Payment Methods Do You Accept?</a></td></tr>
<tr><td align="center">8</td><td align="left">开服务器前必须加一种付款方式，用来核实身份、防滥用</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/why-do-i-need-to-enter-a-payment-method">Why Do I Need to Enter a Payment Method?</a></td></tr>
<tr><td align="center">9</td><td align="left">支付宝充值：Billing 下 Make a Payment → Alipay → 选金额 → Pay with Alipay</td><td align="left"><a href="https://docs.vultr.com/platform/billing/make-account-payments">How to Make Vultr Account Payments</a></td></tr>
<tr><td align="center">10</td><td align="left">信用卡可以只绑卡、$0.00 充值</td><td align="left"><a href="https://docs.vultr.com/platform/billing/make-account-payments">How to Make Vultr Account Payments</a></td></tr>
<tr><td align="center">11</td><td align="left">加密货币充值前要先用信用卡或 PayPal 付过款，加密货币充值不退</td><td align="left"><a href="https://docs.vultr.com/platform/billing/make-account-payments">How to Make Vultr Account Payments</a></td></tr>
<tr><td align="center">12</td><td align="left">绑卡时的小额扣款是预授权，不是真扣，过几个工作日银行自动释放</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/why-is-there-a-small-charge-after-adding-credit-card">Why Is There a Small Charge After Adding a Credit Card?</a></td></tr>
<tr><td align="center">13</td><td align="left">付款方式可以存多个，新加的自动成为默认；删除在 Billing 页卡片旁的菜单里</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/how-can-i-manage-my-payment-methods">How Can I Manage My Payment Methods?</a></td></tr>
<tr><td align="center">14</td><td align="left">账单付不了可能被暂停或终止服务，补交后多数情况自动恢复</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/what-if-im-unable-to-pay-my-invoice">What If I'm Unable to Pay My Invoice?</a></td></tr>
<tr><td align="center">15</td><td align="left">关闭账号：先删掉所有服务，再在注销页或开工单（Account Cancellation）关闭，关闭后不能恢复</td><td align="left"><a href="https://docs.vultr.com/support/platform/profile/can-i-delete-or-close-my-vultr-account">Can I Delete or Close My Vultr Account?</a></td></tr>
<tr><td align="center">16</td><td align="left">快照每 GB 每月 $0.05</td><td align="left"><a href="https://docs.vultr.com/support/platform/billing/does-vultr-charge-for-stored-snapshots">Does Vultr Charge for Stored Snapshots?</a></td></tr>
<tr><td align="center">17</td><td align="left">充值页还能选电汇和礼品码</td><td align="left"><a href="https://docs.vultr.com/platform/billing/make-account-payments">How to Make Vultr Account Payments</a></td></tr>
</tbody>
</table>

```bash
git clone https://github.com/vultr-refund/vultr-vps-refund.git
cd vultr-vps-refund
python3 check_sources.py      # 逐条检查
python3 check_sources.py 1 9  # 只查第 1、第 9 条
```

- 只用 Python 自带的库，不需要 Vultr 账号。每篇文档先取 Markdown 版（网址后面加 .md），取不到再取网页。
- 判断方法：页面里还有没有 CSV 里“核对关键词”那一列的英文原词。找不到就说明文档改过，要重新读原文。
- CSV 各列：编号、说法（中文）、出处标题、网址、核对关键词。

<details>
<summary>运行结果（2026 年 12 月）</summary>

```text
$ python3 check_sources.py
 1. 对得上｜服务不退款，付过的钱是最终的，余额和赠金都不退
 2. 对得上｜账单问题（比如扣错钱）开工单处理
 3. 对得上｜关机（Stop）照样计费，删除（Destroy）才停
 4. 对得上｜按小时计费，最少 1 小时；普通服务器每月最多算 672 小时，GPU 和 VX1 按 730 小时模型
 5. 对得上｜每月 1 日出上个月的账单
 6. 对得上｜账单上有没想到的费用：先看账单历史，常见原因是还在跑的服务、关机没删、超流量
 7. 对得上｜付款方式：信用卡和借记卡（Visa、Mastercard、美国运通、Discover、JCB）、PayPal、支付宝、银联、加密货币（BitPay）
 8. 对得上｜开服务器前必须加一种付款方式，用来核实身份、防滥用
 9. 对得上｜支付宝充值：Billing 下 Make a Payment → Alipay → 选金额 → Pay with Alipay
10. 对得上｜信用卡可以只绑卡、$0.00 充值
11. 对得上｜加密货币充值前要先用信用卡或 PayPal 付过款，加密货币充值不退
12. 对得上｜绑卡时的小额扣款是预授权，不是真扣，过几个工作日银行自动释放
13. 对得上｜付款方式可以存多个，新加的自动成为默认；删除在 Billing 页卡片旁的菜单里
14. 对得上｜账单付不了可能被暂停或终止服务，补交后多数情况自动恢复
15. 对得上｜关闭账号：先删掉所有服务，再在注销页或开工单（Account Cancellation）关闭，关闭后不能恢复
16. 对得上｜快照每 GB 每月 $0.05
17. 对得上｜充值页还能选电汇和礼品码

共查 17 条：17 条对得上，没有要重看的
```

</details>

## 常见问题

**Vultr退款多久到账？**
没有到账这回事，Vultr 不退款。扣错钱的，客服查实后怎么处理以工单回复为准。

**余额可以提现吗？**
不能。余额不退，只能留在账号里开服务器用。

**支付宝付款失败怎么办？**
先确认支付宝那边扣没扣钱；扣了没到账，开工单附上支付宝的付款记录。

**账号很久没用，开服务器提示要验证付款？**
我们遇到过这个提示：“Due to account inactivity, please verify your payment details”。要先用付款方式付一笔钱验证，之后才能开服务器。

**关机放着不用，会扣光余额吗？**
会。关机照样按小时扣费，扣到余额不够还会欠费。不用就删除。

[↑ 回到怎么少花冤枉钱](#vultr退款推荐先按小时试少充钱)
