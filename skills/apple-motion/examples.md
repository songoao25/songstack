# 各平台最短示例

本文件是 `SKILL.md` 的示例附录：每个平台只给能直接抄的最短片段。完整代码与说明见 `packages/` 下各平台的 README。

## Web — Motion

```js
import { motion } from "motion/react";
import { AppleMotion } from "./motion-presets.js";

<motion.div animate={{ x: 100 }} transition={AppleMotion.smooth} />
```

## Web — 原生 JS 弹簧（无依赖）

```js
import { Spring, APPLE_SPRINGS } from "./spring.js";

const s = new Spring({ ...APPLE_SPRINGS.smooth, x: 0 });
s.setTarget(300);
function tick() {
  s.step(1 / 60);
  el.style.transform = `translateX(${s.x}px)`;
  if (!s.isSettled()) requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
```

## Web — CSS linear()（一次性入场，不可打断）

```js
import { APPLE_LINEAR } from "./linear-sampler.js";
el.style.transition =
  `transform ${APPLE_LINEAR.smooth.duration}s linear(${APPLE_LINEAR.smooth.points})`;
el.style.transform = "translateX(100px)";
```

## Android — Jetpack Compose

```kotlin
val offset by animateFloatAsState(
    targetValue = if (open) 300f else 0f,
    animationSpec = AppleMotion.smoothFloat() // dampingRatio 1.0, stiffness 160f
)
```

## Windows — WinUI Composition

```csharp
var visual = ElementCompositionPreview.GetElementVisual(myButton);
AppleMotion.AnimateScale(visual, new Vector3(1.05f, 1.05f, 1f));
```

## Flutter

```dart
final controller = AppleMotion.controller(vsync: this); // 必须是 unbounded
AppleMotion.animateTo(controller, AppleMotion.smooth, 300);
```

## React Native — Reanimated

```tsx
import { appleSpringTo } from './appleMotion';
appleSpringTo(offset, 300, 'smooth'); // { duration: 500, dampingRatio: 1 }
```
