"""
TR 舵机重新扫描（小步精确版）
- 先归中，再每 1 度试探
- 听到任何咔哒立刻 Ctrl+C
"""
from servo import Servo
import time

TR = Servo(14)

print("=== TR 安全扫描 ===")
print("⚠️ 听到咔哒立刻 Ctrl+C\n")

# 1) 慢速归中（关键！）
print("Step 1: 归中 90...")
TR.write(90)
time.sleep(1.5)
input("→ 居中OK？按回车继续...\n")

# 2) 向上扫（90 → 130）
print("Step 2: 90 → 130 扫描，每 1 度")
max_safe = 90
try:
    for a in range(90, 131, 1):
        TR.write(a)
        time.sleep(0.5)
        ok = input(f"  {a}° → 状态? (回车=OK / s=停): ")
        if ok.strip().lower() == 's':
            max_safe = a - 1
            break
        max_safe = a
except KeyboardInterrupt:
    max_safe = a - 1
    print(f"\n⚠️ 中断")

# 归中
TR.write(90)
time.sleep(1)
input(f"\n上限 = {max_safe}，按回车开始向下扫描...\n")

# 3) 向下扫（90 → 50）
print("Step 3: 90 → 50 扫描，每 1 度")
min_safe = 90
try:
    for a in range(90, 49, -1):
        TR.write(a)
        time.sleep(0.5)
        ok = input(f"  {a}° → 状态? (回车=OK / s=停): ")
        if ok.strip().lower() == 's':
            min_safe = a + 1
            break
        min_safe = a
except KeyboardInterrupt:
    min_safe = a + 1
    print(f"\n⚠️ 中断")

# 归中 + 释放
TR.write(90)
time.sleep(1)
TR.off()

print("\n" + "="*40)
print(f"  TR 真实安全范围: {min_safe} - {max_safe}")
print(f"  推荐使用范围: {min_safe + 2} - {max_safe - 2}（留裕度）")
print("="*40)