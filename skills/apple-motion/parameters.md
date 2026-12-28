# 参数速查表

本文件是 `SKILL.md` 的速查附录。完整说明与出处见 `docs/parameters.md`；唯一事实来源是仓库根目录 `tokens/motion.json`。

## 三个弹簧（mass = 1）

| 弹簧 | duration | bounce | ζ | k | c | 落定 | 过冲 |
|---|---|---|---|---|---|---|---|
| smooth | 0.5 s | 0 | 1.0 | 157.9 | 25.13 | 0.735 s | 0% |
| snappy | 0.5 s | 0.15 | 0.85 | 157.91 | 21.36 | 0.70 s | 0.6% |
| bouncy | 0.5 s | 0.30 | 0.7 | 157.91 | 17.59 | 0.82 s | 4.6% |
| interactive | 0.15 s | 0.15 | 0.85 | — | — | — | 手势跟随 |

## 换算（mass = 1）

- `ζ = c / (2·√(k·m))`
- `k = (2π / response)²`
- `c = 4π·ζ / response`
- bounce ≥ 0：`ζ = 1 − bounce`；bounce < 0：`ζ = 1 / (1 + bounce)`
- `response = duration`

## 四个 CA 缓动

| CA 名 | cubic-bezier | CSS |
|---|---|---|
| default | (0.25, 0.1, 0.25, 1) | `ease` |
| easeIn | (0.42, 0, 1, 1) | `ease-in` |
| easeOut | (0, 0, 0.58, 1) | `ease-out` |
| easeInEaseOut | (0.42, 0, 0.58, 1) | `ease-in-out` |

`UIView.animate` 默认 `easeInEaseOut`、0.35 s。

## 时长分档

| 场景 | 时长 |
|---|---|
| 按压反馈 | 100–160 ms |
| Tooltip、Popover | 125–200 ms |
| 下拉框、菜单 | 150–250 ms |
| 弹窗、抽屉 | 200–500 ms |
| Sheet、全屏 | 300–500 ms |

## 各平台参数一行速查

| 平台 | smooth | snappy | bouncy |
|---|---|---|---|
| Web (Motion) | `{ visualDuration: 0.5, bounce: 0 }` | `{ visualDuration: 0.4, bounce: 0.15 }` | `{ visualDuration: 0.5, bounce: 0.3 }` |
| Web (物理) | `k158 / c25` | `k158 / c21` | `k158 / c18` |
| Web (React Spring) | `tension 158, friction 25` | `tension 158, friction 21` | `tension 158, friction 18` |
| Android (Compose) | `dampingRatio 1.0, stiffness 160f` | `dampingRatio 0.85, stiffness 160f` | `dampingRatio 0.7, stiffness 160f` |
| Windows (WinUI) | `DampingRatio 1.0, Period 500 ms` | `DampingRatio 0.85, Period 500 ms` | `DampingRatio 0.7, Period 500 ms` |
| Flutter | `duration 500 ms, bounce 0` | `duration 500 ms, bounce 0.15` | `duration 500 ms, bounce 0.3` |
| React Native | `{ duration: 500, dampingRatio: 1 }` | `{ duration: 400, dampingRatio: 0.85 }` | `{ duration: 500, dampingRatio: 0.7 }` |

## 未验证（标清楚）

- Sheet 曲线 `cubic-bezier(0.32, 0.72, 0, 1)`：社区近似，非苹果官方。
- WinUI `Period ≡ response`：推导值，真机验证。
- Compose 刚度 ~160f：推导值；阻尼比可靠。
- SwiftUI 预设时长：二手来源不一，阻尼比一致。
