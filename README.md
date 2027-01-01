# GAZE · Face-tracking animatronic eyes

What would it take to make a pair of printed eyes look back at someone moving in front of a camera?

I built a pair of animatronic eyes and connected them to TouchDesigner. As a person moves in the camera frame, the mechanism turns the eyes to follow their face.
## Live Demo

Real-time facial tracking using TouchDesigner and 3D-printed animatronic eyes.
[屏幕录制 2027-01-02 000554.zip](https://github.com/user-attachments/files/37082514/2027-01-02.000554.zip)






## How it works

```mermaid
flowchart LR
    A[Camera] --> B[Face Track CHOP]
    B --> C[TouchDesigner control signals]
    C --> D[Servo controller]
    D --> E[Printed eye mechanism]
```

The input is the position of a face in the camera frame. The output is the movement of two physical eyes. The system follows a face without needing to determine where the person is looking.

## Inside TouchDesigner

[Open the network](facetrack.toe) · [Read the frame callback](execute1.py)

Face Track CHOP provides position data. In `simple_texture`, two Math CHOPs process the horizontal and vertical channels. `merge1` combines them and `execute1` sends two comma-separated integers followed by a newline through `serial1` at 115200 baud.

| Channel | Mapping in the saved patch | Output limits |
| --- | --- | --- |
| Horizontal | 90 + 140 × tx | 55 to 125 |
| Vertical | 90 − 80 × ty | 70 to 110 |

The saved patch uses the frame callback. The alternative CHOP Execute callback is disabled. The shared copy has camera and serial input/output switched off and the original camera identifier removed. Select your camera and check the serial port before enabling them.

## Hardware development files

These MicroPython scripts document separate bench tests. The final board-side serial receiver and the `servo` module are not included. Check pin assignments and mechanical travel before running any script. The scripts can move servos immediately.

| File | Purpose |
| --- | --- |
| [Eye motion](eye_motion.py) | Blinking, eyelid movement and vertical motion |
| [Servo test](servo_test.py) | Check six servo channels individually |
| [Horizontal test](horizontal_test.py) | Test left, right and center positions |
| [Servo scan](servo_scan.py) | Explore travel on the upper-right eyelid channel |

## What I built

| Part | Contribution |
| --- | --- |
| Mechanical design and PCB layout | Based on existing open-source designs |
| Fabrication | I printed the mechanical parts and assembled the mechanism. |
| Interaction design | I came up with the idea of using face position to direct the eyes. |
| Integration | I connected Face Track CHOP in TouchDesigner to the physical control system. |

## Testing and observations

I checked the physical eyes in three situations.

| Test | What I observed |
| --- | --- |
| Moving across the frame | The eyes followed my movement in the expected direction. |
| Holding still | The eyes stayed still with no visible jitter. |
| Leaving the frame | The eyes returned to center when tracking was lost. |

These observations are qualitative.

This repository documents my build and integration. The original CAD and PCB files are not redistributed here.
