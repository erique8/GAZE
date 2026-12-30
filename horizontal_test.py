from servo import Servo
import time

servos = {
    'LR': Servo(10),
    'UD': Servo(11),
    'TL': Servo(12),
    'BL': Servo(13),
    'TR': Servo(14),
    'BR': Servo(15),
}

# 测试LR眼球左右移动
servos['LR'].write(90)   # 居中
time.sleep(3)
servos['LR'].write(45)   # 左
time.sleep(3)
servos['LR'].write(135)  # 右
time.sleep(1)
servos['LR'].write(90)   # 回中

# 完成后关闭
for s in servos.values():
    s.off()