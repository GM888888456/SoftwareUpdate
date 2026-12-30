# iOS 游戏源（全能签 / 轻松签）

在 **全能签** 或 **轻松签** 里「添加源」，**优先填这个（JSON，对齐真实公开源 schema）**：

    https://gm888888456.github.io/SoftwareUpdate/source.json

若仍报「添加失败」，按顺序逐个试下面的变体（结构不同，IPA/图标相同）：

| 顺序 | URL | 结构 | 说明 |
|---|---|---|---|
| 1 | source.json | 顶层 dict + apps | ESign schema JSON + 全能签方言别名键 |
| 2 | source_qnq.json | 顶层 dict + apps | 全能签自建源 appstore.json 方言逐字对齐（bundleId/downUrl/icon/minIos/type="4"） |
| 3 | source_apps.plist | 顶层 dict + apps | plist 干净标准键 |
| 4 | source.plist | 顶层 dict + apps+appList | plist 全别名版 |
| 5 | source_list.plist | 顶层 dict + list/data/source/items | plist 包装键变体 |
| 6 | source_array.plist | 顶层直接数组 | plist 裸数组 |
| 7 | source_itms.plist | items→assets/metadata | itms-services 企业分发清单（OTA 安装用，非源格式） |

## 添加源步骤

1. 打开 全能签 / 轻松签
2. 进入「资源」/「源」页面，点右上角「+」或「添加源」
3. 粘贴上面的 URL，确认
4. 列表里出现应用后，点应用 →「下载」→ 下载完成后点「签名安装」（用自己的证书/描述文件签名）
5. 签名安装完成后在主屏幕打开应用

## 当前应用

| 应用 | 版本 | Bundle ID | 大小 | IPA |
|---|---|---|---|---|
| 遗弃之地 0.1.83 完整版（镜像服）· 游戏 | 0.1.83 (build 18 · 未签名需重签) | com.hortor.abandonedplace.pvt | 36MB | [AbandonedPlace_v1.0.16_b18_083.ipa](https://github.com/GM888888456/AbandonedPlace/releases/download/v1.0.16-b18-083/AbandonedPlace_v1.0.16_b18_083.ipa) |
| DeepSeek Harness（复刻版）· 工具 | 0.3.7 (build 9) | online.xkit.harness | 311KB | [DeepSeekHarness.ipa](https://github.com/GM888888456/DeepSeekHarness/releases/download/ipa-build-19/DeepSeekHarness.ipa) |

> 遗弃之地 0.1.83 完整版（b18）：指向新服务器 36.139.112.191:8088 的全新客户端（内置 main 8ca0r / game 6f589）；0.1.83 全套 0.1.83 资源/UI/配置 + 冬至活动（6101–6110）；内置 settings 的 bundleVers 同步最新；未签名包需重签；覆盖安装请先删除旧版。SHA-256 7b31a4a53cc9eadf767f1da91b71a177d0ea628ff11b94eb8a8a418f2b0f3529。
> DeepSeek Harness 0.3.7（build 9）：全屏 + viewport-fit=cover，由 DSH 网页用 env(safe-area-inset-*) 适配手机；arm64，iOS 17+。SHA-256 8414fc5b1ab5f902fa7831e06e3e02772e0677a8ea557f72352fc6e8ddf127e3。

## 下载链接说明

源内主 downloadUrl/downloadURL/downUrl = **GitHub 原始直链**（有代理的用户走代理直连 github.com 更快）；
githubProxyUrl/ghProxyUrl 别名字段保留 https://gh-proxy.com/<直链> 代理链接，供未开代理或直链不通时回退。

## 更新方式

仓库根目录 build_source.py 是源的生成脚本：在 APPS 列表里追加应用条目，
重跑 build_source.py 与 make_variants.py 生成全变体文件，提交推送即可（Pages 自动重新发布，App 内下拉刷新源即可看到）。
