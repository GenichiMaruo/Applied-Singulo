## Applied Singulo 0.3.4 / Singulo 1.0.x

The loader range `[1.0.0,1.1.0-alpha)` accepts 1.0.x patches, excludes 1.0.0 release candidates and stops before 1.1.0 alpha, beta and RC builds. This is not a guarantee for future patches or prereleases.
For future releases, keep the runtime range open to patches within the same major.minor line unless a known incompatibility requires otherwise. Keep exact SHA-256 pins for verification separate and reassess compatibility at each minor or major update. The build and GameTests stay pinned to Singulo 1.0.0 (the minimum).
CI verifies the public CurseForge downloads for [1.20.1 Forge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10772474) or [1.20.1 NeoForge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10772486) against the pinned SHA-256 values. Only maintained-branch CI artifacts are eligible for promotion. Keep the 0.2.8 tags for 0.30.x.

## Applied Singulo 0.3.3 / Singulo 1.0.0

The exact dependency is `[1.0.0]`. GameTests must report that version at runtime.
CI verifies the public CurseForge downloads for [1.20.1 Forge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10772474) or [1.20.1 NeoForge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10772486) against the pinned SHA-256 values. Only maintained-branch CI artifacts are eligible for promotion. Keep the 0.2.8 tags for 0.30.x.

## Applied Singulo 0.3.2 / Singulo 1.0.0-rc3

The exact dependency is `[1.0.0-rc3]`. GameTests must report that version at runtime.
CI verifies the public CurseForge downloads for [1.20.1 Forge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10682627) or [1.20.1 NeoForge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10682655) against the pinned SHA-256 values. Only maintained-branch CI artifacts are eligible for promotion. Keep the 0.2.8 tags for 0.30.x.

## Applied Singulo 0.3.1 / Singulo 1.0.0-rc2

The exact dependency is `[1.0.0-rc2]`. GameTests must report that version at runtime.
CI verifies the public CurseForge downloads for [1.20.1 Forge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10620118) or [1.20.1 NeoForge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10620149) against the pinned SHA-256 values. Only maintained-branch CI artifacts are eligible for promotion. Keep the 0.2.8 tags for 0.30.x.

## Applied Singulo 0.3.0 / Singulo 1.0.0-rc1

The exact dependency is `[1.0.0-rc1]`. GameTests must report that version at runtime.
CI verifies the public CurseForge downloads for [1.20.1 Forge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10565170) or [1.20.1 NeoForge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10565187) against the pinned SHA-256 values. Only maintained-branch CI artifacts are eligible for promotion. Keep the 0.2.8 tags for 0.30.x.

## Applied Singulo 0.2.8 / Singulo 0.30.x

The runtime dependency is `[0.30.0,0.31.0)`. The canonical build and release receipt still use the existing, SHA-256-pinned public Singulo 0.30.0 dependency. The same hosted job also runs the full GameTests against the matching, independently hash-verified public Singulo 0.30.1 file; the patch test does not produce a publication artifact. A successful job requires both runs and verifies the Core version actually loaded in each.

## Applied Singulo 0.2.7 / Singulo 0.30.0

Integration tests must use the exact matching public Singulo 0.30.0 JAR, verified against the pinned SHA-256 in `tools/dependencies.json`. The `-PsinguloJar` override remains for local candidate testing only and does not qualify an artifact for publication.

> このブランチは1.20.1移植用です。以下の1.21.1の記録は元実装の履歴として残しています。
> 現在のローダー、JAR、依存、検証状況は [移植記録](0.1.0/port-1.20.1.md) と README が優先です。

# 開発・配布ルール

- 既定・維持ブランチ `1.21.1`、開発は `feature/<version>`、修正は `fix/<topic>`。
- JAR は `Applied-Singulo-<version>-<Minecraft><loader>.jar`。NeoForge=N、将来Forgeを作る場合はF。
- 0.1.0 の配布区分は Beta。公開承認後のタグは `v0.1.0`。今回はタグ・Release・配布サイト公開をしません。
- `./gradlew --no-daemon build` と `python3 tools/check_distribution.py` を通す。依存 JAR は `tools/dependencies.json` に固定する（公開版は URL・SHA-256、未公開版はソースのコミット）。
- 実装後は実依存でクライアント・専用サーバー・GameTest を追加し、0件実行は失敗扱いにする。
- CI は contents:read のみ。秘密情報を使わず、pull_request_target は使わない。
- 公開時は成功CIの同一成果物を昇格し、依存・ローダー・既存公開物・ハッシュを確認。自動再送やタグ移動で検証を迂回しない。
- AE2 は appeng.api を優先。内部クラスの mixin/reflection を前提にしない。AE2 風の画面とパネルのため、AE2 の画面・メニュー基盤（`AEBaseScreen`/`AEBaseMenu`/`MenuTypeBuilder`/`InitScreens`/`PriorityMenu` 用の `IPriorityHost`）と部品基盤（`AEBasePart`/`PartItem`）だけは直接使う（継承のみ、mixin・reflection なし）。使う箇所は `me/AndroidInterface*`、`client/` に限る。AE2 の画面スタイル JSON とその背景画像は AE2 の名前空間でしか読まれないため、`assets/ae2/screens/applied_singulo/` と `assets/ae2/textures/guis/applied_singulo/` に置く。
- Singulo は公開 API `io.github.genichimaruo.singulo.api.android`（0.19.0 の `AndroidEscrows`・`AndroidOrders`）を使う。残る内部依存は作業場所カードの読み取りだけで、`bridge/SinguloLinks` に閉じ込める（[採用状況](0.1.0/singulo-api-proposal.md)）。
- メタデータの依存範囲は動作保証ではない。広げる際は実ゲームで再検証する。

## Singulo dependency

Applied Singulo now requires **Singulo 0.19.0**, for the private crafting escrow (`AndroidEscrows`) and recipe snapshots (`AndroidOrders.recipes`). Singulo 0.19.0 is **not released yet**: `tools/dependencies.json` pins the development commit `d12d72c0...` (see `tools/dependencies.json`) instead of a download URL and hash. It is a commit on Singulo `feature/0.19.0` (pushed): the private escrow API plus the escrow trip-size fix, `AndroidSharedStorage`, multi-step escrow, the large-slot fetch fix and machine/fluid escrow.

- `./gradlew runClient` (or any build) runs `fetchDependencies`. It `git archive`s that exact commit from `../Singulo` when that clone has it, or fetches it from GitHub, builds it with Singulo's own wrapper into `libs/Singulo-0.19.0-1.21.1N.jar` (first run only, about 1-2 minutes), and records the commit in `libs/Singulo-0.19.0-1.21.1N.jar.commit`. The Singulo working tree and branches are never touched; changing the pinned commit rebuilds.
- `-PsinguloJar=/path/Singulo.jar` still overrides it.
- `tools/check_distribution.py` prints **NOT PUBLISHABLE** while any dependency is unreleased. Before publishing, replace the entry with the released Singulo 0.19.0 URL and SHA-256 and re-run the GameTests.
- The metadata range is `[0.19.0,0.20.0)`.


## Singulo 0.23 compatibility (Applied Singulo 0.2.2)

CI validates against the official CurseForge Singulo 0.23.0 JAR for each supported loader. The runtime range is [0.21.0,0.24.0). Releases still require the maintained-branch CI receipt, exact immutable tags, and the existing CurseForge upload guard.

## Applied Singulo 0.2.4 / Singulo 0.26.0 (pre-release)

Core [PR #123](https://github.com/GenichiMaruo/Singulo/pull/123) head ad6dc4c36986d6937067b8b0e8624fb4aad851a2 and tested merge source 63daf52eed1e4c6cfcf4e62c0a3a1e4542a4390a, [CI run 48264753705](https://github.com/GenichiMaruo/Singulo/actions/runs/48264753705). The source pin is explicitly unreleased, so CI withholds the release receipt. Before publication, replace the source pin with its approved CurseForge JAR URL and SHA-256 for the same loader, then rerun all tests and use only the new maintained-branch receipt. Do not publish any candidate based on the unreleased pin.


## Applied Singulo 0.2.5 / Singulo 0.27.0 (pre-release)

Applied Singulo requires exactly Singulo 0.27.0. Integration CI uses the public CurseForge JAR for [1.20.1 / Forge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10214806) and [1.20.1 / NeoForge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10214810) and verifies its SHA-256 against tools/dependencies.json before running the production checks.

## Applied Singulo 0.2.6 / Singulo 0.28.0

This version requires exactly Singulo 0.28.0. Integration CI downloads the public Core JAR for [1.20.1 Forge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10286285) and [1.20.1 NeoForge](https://www.curseforge.com/minecraft/mc-mods/singulo/files/10286307) and verifies the SHA-256 in tools/dependencies.json for the selected loader before building and running GameTests. A release still requires the exact maintained-branch CI receipt. Use the existing -PsinguloJar override only for local experiments; override builds and PR artifacts cannot be published.
