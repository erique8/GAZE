from servo import Servo
import time

servos = {
    'LR (左右)': Servo(10),
    'UD (上下)': Servo(11),
    'TL (左上眼睑)': Servo(12),
    'BL (左下眼睑)': Servo(13),
    'TR (右上眼睑)': Servo(14),
    'BR (右下眼睑)': Servo(15),
}

try:
    for name, servo in servos.items():
        print(f"测试: {name}")
        
        servo.write(95)
        time.sleep(1)
        print(f"  85度")
        
        servo.write(85)
        time.sleep(1)
        print(f"  95度")
        
        servo.write(90)
        time.sleep(2)        # ← 改成2秒，能看到真的在90度
        print(f"  90度 (中位)")
        
        servo.off()
        print(f"{name} 测试完成 ✓\n")
        time.sleep(0.5)
finally:
    for servo in servos.values():
        servo.off()
    print("所有舵机已停止")