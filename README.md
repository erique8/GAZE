# GAZE · Face-tracking animatronic eyes

What would it take to make a pair of printed eyes look back at someone moving in front of a camera?

I built a pair of animatronic eyes and connected them to TouchDesigner. As a person moves in the camera frame, the mechanism turns the eyes to follow their face.

## How it works

```mermaid
flowchart LR
    A[Camera] --> B[Face Track CHOP]
    B --> C[TouchDesigner control signals]
    C --> D[Servo controller]
    D --> E[Printed eye mechanism]
```

The input is the position of a face in the camera frame. The output is the movement of two physical eyes. The system follows a face without needing to determine where the person is looking.

## What I built

| Part | Contribution |
| --- | --- |
| Mechanical design and PCB layout | Based on existing open-source designs |
| Fabrication | I printed the mechanical parts and assembled the mechanism. |
| Interaction design | I came up with the idea of using face position to direct the eyes. |
| Integration | I connected Face Track CHOP in TouchDesigner to the physical control system. |

## What I want to test next

- **Movement direction** — Move left and right across the frame and check the response from the front of the mechanism.
- **Stability** — Hold still at the center and near the edges of the frame. Compare how much the eyes jitter.
- **Tracking loss** — Leave the frame and return. Check how the eyes respond when tracking resumes.

This repository documents my build and integration. The original CAD and PCB files are not redistributed here.
