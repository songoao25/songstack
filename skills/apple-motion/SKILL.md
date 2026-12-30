---
name: apple-motion
description: 苹果动效体系操作手册：三弹簧（smooth/snappy/bouncy）参数与用法。做任何动效、过渡、手势、弹窗、列表增删时加载，不凭印象写缓动曲线。
---

# apple-motion — Agent 操作手册

> 本文件是给任何 Agent 用的操作手册。读完它就能直接按苹果动效体系做项目，不用再翻整个仓库。仓库是本源（参数与代码的唯一事实来源），本 Skill 是接口。

## 什么时候加载

**做任何动效时加载。** 包括：页面过渡、弹窗/抽屉/表单、按钮反馈、手势拖动、列表增删、数字变化、加载状态、任何 `transition` / `animation` / 弹簧。不要凭印象写缓动曲线——先查本文件的参数表。

## 核心模型：弹簧，不是曲线

苹果的动效体系核心是**弹簧（spring）**，不是固定缓动曲线。自 iOS 7 起几乎所有系统动效都是弹簧；iOS 17 起默认就是平滑弹簧，用 **duration（时长）+ bounce（弹跳）** 两个感知参数描述。整个体系只有**三个弹簧**——一个性格、三个弹簧，超过三个就是错的。

## 三个弹簧（mass = 1，全部参数）

| 弹簧 | duration | bounce | 阻尼比 ζ | 刚度 k | 阻尼 c | 落定 | 过冲 | 用途 |
|---|---|---|---|---|---|---|---|---|
| **smooth** | 0.5 s | 0 | 1.0 | 157.9 | 25.13 | 0.735 s | 0% | 默认。绝大多数界面动效。 |
| **snappy** | 0.5 s | 0.15 | 0.85 | 157.91 | 21.36 | 0.70 s | 0.6% | 开关、菜单、快速反馈。 |
| **bouncy** | 0.5 s | 0.30 | 0.7 | 157.91 | 17.59 | 0.82 s | 4.6% | 仅用于活泼/庆祝场景。 |

另有一个 **interactive**（手势跟随）：duration 0.15 s、bounce 0.15、ζ 0.85，响应短、手指 1:1 跟随。

完整参数（含系统级实测值、时长分档）见仓库根目录 `tokens/motion.json`，换算公式见 `docs/parameters.md`。

### 换算公式（mass = 1）

- 阻尼比：`ζ = c / (2·√(k·m))`
- 刚度：`k = (2π / response)²`
- 阻尼：`c = 4π·ζ / response`
- bounce ≥ 0 时：`ζ = 1 − bounce`；bounce < 0 时：`ζ = 1 / (1 + bounce)`
- 新 API 里：`response = duration`

## 四个 CA 缓动曲线（不用弹簧时才用）

| CA 名 | cubic-bezier | CSS |
|---|---|---|
| `default` | (0.25, 0.1, 0.25, 1) | `ease` |
| `easeIn` | (0.42, 0, 1, 1) | `ease-in` |
| `easeOut` | (0, 0, 0.58, 1) | `ease-out` |
| `easeInEaseOut` | (0.42, 0, 0.58, 1) | `ease-in-out` |

`UIView.animate` 无参数时默认 `easeInEaseOut`、0.35 s。

## 时长分档（定时曲线用；弹簧没有固定时长）

| 场景 | 时长 |
|---|---|
| 按压/点按反馈 | 100–160 ms |
| Tooltip、Popover | 125–200 ms |
| 下拉框、菜单 | 150–250 ms |
| 弹窗、抽屉 | 200–500 ms |
| Sheet、全屏 | 300–500 ms |

规则：除弹窗/抽屉/Sheet 外，界面动效不超过 300 ms；超过 400 ms 的定时过渡会感觉慢。弹簧的落定时间由参数决定、与距离基本无关——10 px 和 1000 px 用同一套参数。

## 各平台怎么用（只给关键片段，完整代码见 `packages/`）

### Web — `packages/web/`

首选 Motion（Framer Motion），`visualDuration` + `bounce` 与 SwiftUI 是同一套感知模型：

```js
import { AppleMotion } from "./motion-presets.js";
// smooth：{ type: "spring", visualDuration: 0.5, bounce: 0 }
// snappy：{ type: "spring", visualDuration: 0.4, bounce: 0.15 }
// bouncy：{ type: "spring", visualDuration: 0.5, bounce: 0.3 }
<motion.div animate={{ x: 100 }} transition={AppleMotion.smooth} />
```

无依赖时用 `spring.js`（原生 JS 弹簧，`APPLE_SPRINGS` + `Spring` 类）；一次性入场动效可用 `linear-sampler.js` 把弹簧采样成 CSS `linear()`（可跑演示见 `demo/index.html`）。React Spring 用 `tension: 158, friction: 25/21/18`。

### Android — `packages/android/`

Jetpack Compose 直接说苹果的语言（阻尼比 + 刚度）：

```kotlin
spring(dampingRatio = 1.0f,  stiffness = 160f)  // smooth
spring(dampingRatio = 0.85f, stiffness = 160f)  // snappy
spring(dampingRatio = 0.7f,  stiffness = 160f)  // bouncy
```

完整辅助见 `AppleMotion.kt`（`AppleMotion.smoothFloat()` 等）。Views 只用于老代码，见 `packages/android/README.md`。

### Windows — `packages/windows/`

WinUI Composition 弹簧（`DampingRatio` + `Period`，Period 即 response）：

```csharp
var spring = AppleMotion.SnappyVector3(compositor); // DampingRatio 0.85, Period 500 ms
spring.FinalValue = new Vector3(0f, 200f, 0f);
visual.StartAnimation("Offset", spring);
```

完整辅助见 `AppleMotion.cs`。WPF / Electron / Tauri 走 Web 路线。

### Flutter — `packages/flutter/`

`withDurationAndBounce` 与 SwiftUI 接口完全一致：

```dart
AppleMotion.animateTo(controller, AppleMotion.smooth, 300);
```

必须用 `AnimationController.unbounded`（有界控制器会悄悄吃掉过冲）。完整辅助见 `apple_motion.dart`。

### React Native — `packages/react-native/`

Reanimated `withSpring`，**只用 duration-based 配置**：

```ts
appleSpringTo(offset, 300, 'smooth'); // { duration: 500, dampingRatio: 1 }
appleSpringTo(offset, 1, 'snappy');   // { duration: 400, dampingRatio: 0.85 }
```

完整辅助见 `appleMotion.ts`。

## 铁律（违反即错）

1. **Motion 默认参数绝不能直接用。** Motion 默认弹簧是刚度 100 / 阻尼 10（ζ 0.5，过冲 16.3%，落定 1.275 s），比任何苹果预设都弹得多、慢得多。必须显式传上面三个预设之一。同理：Compose 默认刚度 1500（落定 0.24 s，快三倍）不能直接用；Reanimated 物理默认值（mass 4 / k 900 / c 120）不能直接用。
2. **只动 transform + opacity。** 绝不动 width/height/top/left。blur / backdrop-filter 很贵，绝不要 animate 它。
3. **颜色/透明度永不超调，ζ 恒 1.0。** 非空间属性一律用 smooth。超调的淡入淡出看起来像闪烁。
4. **手势结束要交接速度。** 弹簧的初始速度必须等于松手那一刻的速度（取最后 50–100 ms 的指针采样）。SwiftUI/Compose 会自动做；Web、Flutter、Reanimated 要自己传 `velocity`。
5. **指针按下就响应，不要等 click/release。** 手势过程中 1:1 跟随；过渡中绝不锁输入；被打断时从当前位置（presentation value）起动画，不要从目标值起。
6. **Bounce 靠动量挣来，不是按组件类型给。** 点按打开的菜单/弹窗：bounce 0 / ζ 1.0；甩动/抛掷/拖动松手：bounce 0.15–0.2 / ζ 0.8–0.85；bounce > 0.4 只用于庆祝。
7. **尊重 reduced-motion。** 跟随系统设置（Web `prefers-reduced-motion`、iOS `accessibilityReduceMotion`、安卓“移除动画”、Reanimated `reduceMotion: System`）。开启时：把位移/缩放/视差换成约 150 ms 的交叉淡入淡出或无动效，收紧弹簧去掉弹跳。动效绝不能是信息的唯一载体。
8. **120 Hz 下帧预算是 8 ms，不是 16.7 ms。** 在中档手机上实测。

## 未验证的项（必须标注清楚，不许写成苹果官方值）

- Sheet 曲线 `cubic-bezier(0.32, 0.72, 0, 1)`（420–500 ms）：社区广为引用，**未在任何苹果文档中找到**，按社区近似处理。
- WinUI `Period ≡ response` 映射：由两者定义推导得出，非苹果或微软官方说法，真机验证。
- Compose 刚度 ~160f ↔ 苹果 k ≈ 158：推导值；阻尼比（0.85–1.0）是无量纲的，是其中可靠的部分。
- SwiftUI 预设时长：各二手来源说法不一（阻尼比一致）；时长可能随 iOS 版本变化。
- Salaja 实测值是 iOS 27 模拟器数据，非真机 iPhone 实测；覆盖范围只有 app-open/genie + SwiftUI 预设。

## 再往下读

- 全部参数与换算：`docs/parameters.md`
- HIG 动效原则：`docs/principles.md`
- 各平台对照：`docs/platforms.md`
- 全部出处：`docs/sources.md`
- 参数速查表：`skill/parameters.md`
- 各平台最短示例：`skill/examples.md`
