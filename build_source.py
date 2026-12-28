#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 全能签/轻松签 资源源 source.plist。

追加新应用：在 APPS 列表里加一个 dict，重跑本脚本，git push 即可。
字段用别名全覆盖（name/title/appName、ipa/downloadUrl/... 等），
兼容不同签名 App 的解析键名；多余键会被解析器忽略。
"""
import plistlib, sys, datetime

PAGES_BASE = "https://gm888888456.github.io/SoftwareUpdate"
# 国内下载加速代理（实测 gh-proxy.com 200+字节一致）；github 字段保留原始直链作别名
GH_PROXY = "https://gh-proxy.com/"

# 更新约定（用户定 2026-12-13）：每次新 build，desc/changelog 删掉旧的、输入新的
# （只保留当前 build 信息），不累积追加历史。
# A? 编号映射（用户定）：build16=A1，build17-cave=A2，build18=A3；name 体现当前编号
# （如「遗弃之地 1.16 A4」），version/build 字段同步 CFBundleShortVersionString/CFBundleVersion。
# 当前映射：build16=A1，build17-cave=A2，build18=A3（superseded），build19=A4（superseded），build20=A5（superseded），build21=A6。
APPS = [
    # ================= 分类：游戏 =================
    {
        "name": "遗弃之地 0.1.83 完整版（镜像服）",
        "version": "0.1.83",
        "build": "18",
        "bid": "com.hortor.abandonedplace.pvt",
        "icon": f"{PAGES_BASE}/icons/abandonedplace-icon-120.png",
        "desc": ("遗弃之地 0.1.83 完整版（镜像服 b18）：指向新服务器 36.139.112.191:8088 的全新客户端（内置 main 8ca0r / game 6f589）；0.1.83 全套最新资源/UI/配置 + 冬至活动（6101–6110）。未签名需重签；覆盖安装请先删除旧版。SHA-256 7b31a4a53cc9eadf767f1da91b71a177d0ea628ff11b94eb8a8a418f2b0f3529；CFBundleVersion=18；BundleID com.hortor.abandonedplace.pvt。"),
        "ipa": "https://github.com/GM888888456/AbandonedPlace/releases/download/v1.0.16-b18-083/AbandonedPlace_v1.0.16_b18_083.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/AbandonedPlace/releases/download/v1.0.16-b18-083/AbandonedPlace_v1.0.16_b18_083.ipa",
        "size": "36MB",
        "size_bytes": 37762759,
        "changelog": ("b18（0.1.83 完整版）：服务器迁至 36.139.112.191:8088（客户端内置地址同步更新），bundleID 改为 com.hortor.abandonedplace.pvt，构建号 18；其余同 b17（新登录界面 + 整套 0.1.83 资源/配置/冬至活动）。未签名需重签；覆盖安装请先删除旧版。SHA-256 7b31a4a53cc9eadf767f1da91b71a177d0ea628ff11b94eb8a8a418f2b0f3529。"),
        "author": "GM888888456",
        "category": "游戏",
        "min_os": "13.0",
    },
    # ================= 分类：游戏（续） =================
    # 亡灵杀手（install-fail 待修，修好后加回，category 游戏）

    # ================= 分类：工具 =================
    {
        "name": "DeepSeek Harness",
        "version": "0.3.1",          # CFBundleShortVersionString
        "build": "3",                 # CFBundleVersion
        "bid": "online.xkit.harness",
        "icon": f"{PAGES_BASE}/icons/dsh-icon-120.png",
        "desc": ("DeepSeek Harness 复刻版 iOS 客户端：手机全屏连接自己电脑上运行的 Harness；"
                 "多连接管理/钥匙串存储/每连接独立网站数据/外观双向同步/十种界面语言。"
                 "v0.3.1 修复主题桥自激循环（耗电 75%/小时、发热、卡顿的根因）。"
                 "一比一复刻 App Store DeepHarness（online.xkit.harness）。arm64，iOS 17+。"
                 "SHA-256 63503cb30ac98906b43dff259618784e38937a7c1f009850a68f376cb7c1bd8e。"),
        "ipa": "https://github.com/GM888888456/DeepSeekHarness/releases/download/ipa-build-12/DeepSeekHarness.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/DeepSeekHarness/releases/download/ipa-build-12/DeepSeekHarness.ipa",
        "size": "310KB",
        "size_bytes": 317145,
        "changelog": ("v0.3.1（build 3）：修复主题桥双侧自激循环——native 无条件 evaluateJavaScript 推主题、"
                      "页面 MutationObserver 回传、@Published 无同值短路再推，实测每秒上万次往返，"
                      "导致发热卡顿、1 小时掉 75% 电；本次全部加幂等守卫（桥写入/回声忽略/监听收窄到自有属性）。"
                      "SHA-256 63503cb30ac98906b43dff259618784e38937a7c1f009850a68f376cb7c1bd8e；覆盖安装无需删旧版。"),
        "author": "GM888888456",
        "category": "工具",
        "min_os": "17.0",
    },
    # DeepSeek Harness（本地 /root/DeepSeek-Harness.ipa / DeepHarness-fixed.ipa，
    #   上传到 release 后按下面模板加条目）：
    # {
    #     "name": "DeepSeek Harness",
    #     "version": "<CFBundleShortVersionString>",
    #     "bid": "<bid>",
    #     "icon": f"{PAGES_BASE}/icons/dsh-icon-120.png",
    #     "desc": "...",
    #     "ipa": "<release 直链>",
    #     "size": "...",
    #     "changelog": "...",
    #     "author": "GM888888456",
    #     "category": "工具",
    #     "min_os": "...",
    # },
    # AstrBot iOS（本地 /root/Astrbot-iOS.ipa / /root/AstrBotConsole.ipa，同上模板）
]

# delisted 条目不进源输出（下架开关：删除条目里的 delisted 标志即恢复上架）
APPS = [a for a in APPS if not a.get("delisted")]


def app_entry(a):
    e = {
        # 名称
        "name": a["name"], "title": a["name"], "appName": a["name"],
        # 版本
        "version": a["version"], "versionName": a["version"],
        "build": a.get("build", ""), "buildVersion": a.get("build", ""),
        # Bundle ID（大小写别名全覆盖）
        "bundleIdentifier": a["bid"], "bundleId": a["bid"], "bundleid": a["bid"],
        "bundleID": a["bid"], "identifier": a["bid"],
        # 图标
        "icon": a["icon"], "iconUrl": a["icon"], "iconURL": a["icon"], "appIcon": a["icon"],
        # 描述
        "desc": a["desc"], "description": a["desc"], "summary": a["desc"],
        # 主键 = GitHub 原始直链；ghproxy 代理保留为别名字段（无代理/直链不通回退）
        "githubUrl": a["ipa"],
        "githubProxyUrl": a.get("proxy", ""), "ghProxyUrl": a.get("proxy", ""),
        "ipa": a["ipa"], "downloadUrl": a["ipa"], "downloadURL": a["ipa"],
        "installUrl": a["ipa"], "url": a["ipa"], "packageUrl": a["ipa"],
        "appUrl": a["ipa"], "ipaUrl": a["ipa"],
        # 大小
        "size": a["size"], "fileSize": a["size"], "sizeText": a["size"], "appSize": a["size"],
        # 作者/分类/系统要求
        "author": a.get("author", ""), "publisher": a.get("author", ""),
        "category": a.get("category", "游戏"),
        "minOSVersion": a.get("min_os", ""), "minimumOSVersion": a.get("min_os", ""),
        # 更新说明
        "update": a.get("changelog", ""), "updateDescription": a.get("changelog", ""),
        "changelog": a.get("changelog", ""), "releaseNotes": a.get("changelog", ""),
        "whatsNew": a.get("changelog", ""),
    }
    return e


def build():
    entries = [app_entry(a) for a in APPS]
    root = {
        "apps": entries,
        "appList": entries,          # 别名键：部分解析器读 appList
        "name": "GM888888456 游戏源",
        "title": "GM888888456 游戏源",
        "updateDate": datetime.date.today().isoformat(),
    }
    data = plistlib.dumps(root, fmt=plistlib.FMT_XML)
    with open("publish/source.plist", "wb") as f:
        f.write(data)
    # 同内容 .xml 副本：GitHub Pages 对 .plist 给 application/octet-stream，
    # 对 .xml 给 application/xml；个别解析器在意 content-type 时可改用 source.xml URL。
    with open("publish/source.xml", "wb") as f:
        f.write(data)
    # 回读校验
    with open("publish/source.plist", "rb") as f:
        back = plistlib.load(f)
    assert len(back["apps"]) == len(APPS)
    print(f"OK: {len(APPS)} app(s) -> publish/source.plist + source.xml ({len(data)} bytes)")


if __name__ == "__main__":
    build()