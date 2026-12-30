"""
EyeMech 灵动版 - 缓动 + 联动 + 微动
MicroPython兼容版
"""

from servo import Servo
import time
import random

# ============ 舵机定义 ============
UD = Servo(11)
TL = Servo(12)
BL = Servo(13)
TR = Servo(14)
BR = Servo(15)

# ============ 参数 ============
UD_UP = 100
UD_DOWN = 80
UD_CENTER = 90

TL_OPEN = 100
BL_OPEN = 65
TR_OPEN = 90
BR_OPEN = 100

TL_CLOSE = 75
BL_CLOSE = 95
TR_CLOSE = 110
BR_CLOSE = 70

# 当前状态(用于缓动)
current_ud = UD_CENTER
current_tl = TL_OPEN
current_bl = BL_OPEN
current_tr = TR_OPEN
current_br = BR_OPEN

# ============ 缓动函数 ============

def smooth_move(servo, current, target, steps=15, delay=0.015):
    if current == target:
        return target
    step_size = (target - current) / steps
    for i in range(steps):
        new_val = current + step_size * (i + 1)
        servo.write(int(new_val))
        time.sleep(delay)
    return target

# ============ 动作函数 ============

def look(ud_target, speed='normal'):
    global current_ud
    if speed == 'fast':
        steps, delay = 8, 0.01
    elif speed == 'slow':
        steps, delay = 25, 0.02
    else:
        steps, delay = 15, 0.015
    current_ud = smooth_move(UD, current_ud, ud_target, steps, delay)

def set_eyelids(tl, bl, tr, br, steps=10, delay=0.01):
    global current_tl, current_bl, current_tr, current_br
    
    tl_step = (tl - current_tl) / steps
    bl_step = (bl - current_bl) / steps
    tr_step = (tr - current_tr) / steps
    br_step = (br - current_br) / steps
    
    for i in range(steps):
        TL.write(int(current_tl + tl_step * (i + 1)))
        BL.write(int(current_bl + bl_step * (i + 1)))
        TR.write(int(current_tr + tr_step * (i + 1)))
        BR.write(int(current_br + br_step * (i + 1)))
        time.sleep(delay)
    
    current_tl = tl
    current_bl = bl
    current_tr = tr
    current_br = br

def eyes_open():
    set_eyelids(TL_OPEN, BL_OPEN, TR_OPEN, BR_OPEN)

def eyes_close():
    set_eyelids(TL_CLOSE, BL_CLOSE, TR_CLOSE, BR_CLOSE)

def blink():
    set_eyelids(TL_CLOSE, BL_CLOSE, TR_CLOSE, BR_CLOSE, steps=4, delay=0.005)
    time.sleep(0.05)
    set_eyelids(TL_OPEN, BL_OPEN, TR_OPEN, BR_OPEN, steps=5, delay=0.005)

def double_blink():
    blink()
    time.sleep(0.15)
    blink()

def micro_movement():
    global current_ud
    offset = random.randint(-1, 1)
    new_target = current_ud + offset
    if new_target > UD_UP:
        new_target = UD_UP
    if new_target < UD_DOWN:
        new_target = UD_DOWN
    UD.write(new_target)
    current_ud = new_target

def random_uniform(a, b):
    """MicroPython兼容的随机浮点数"""
    return a + random.random() * (b - a)

def release_all():
    for s in [UD, TL, BL, TR, BR]:
        s.off()

# ============ 主程序 ============

print("=" * 30)
print("👁️ 灵动眼睛")
print("按 Ctrl+C 停止")
print("=" * 30)

try:
    print("\n初始化...")
    UD.write(UD_CENTER)
    eyes_open()
    time.sleep(1)
    
    while True:
        # 加权随机选动作
        r = random.randint(1, 100)
        if r <= 30:
            action = 'look'
        elif r <= 70:
            action = 'micro'
        elif r <= 85:
            action = 'blink'
        else:
            action = 'stay'
        
        if action == 'look':
            # 随机选个方向
            choices = [UD_UP, UD_DOWN, UD_CENTER, UD_CENTER]
            target = choices[random.randint(0, len(choices)-1)]
            
            # 随机速度
            speeds = ['fast', 'normal', 'slow']
            speed = speeds[random.randint(0, 2)]
            
            print(f"看 -> {target}度 ({speed})")
            look(target, speed)
            time.sleep(random_uniform(0.5, 1.5))
        
        elif action == 'micro':
            micro_movement()
            time.sleep(random_uniform(0.3, 0.8))
        
        elif action == 'blink':
            if random.random() < 0.2:
                print("双眨眼!")
                double_blink()
            else:
                print("眨眼")
                blink()
            time.sleep(random_uniform(0.3, 1.0))
        
        else:  # stay
            time.sleep(random_uniform(0.5, 2.0))

except KeyboardInterrupt:
    print("\n停止程序")
    UD.write(UD_CENTER)
    eyes_open()
    time.sleep(0.5)
    release_all()
    print("舵机已释放 ✓")