# 🦾 Robotic-Arm 3D Printer — Free-Form Extrusion Platform

> *A custom-engineered 5-axis robotic manipulator exploring free-form additive manufacturing, actuator integration, and embedded motion control — built from the ground up using consumer-grade hardware.*

![Project Status](https://img.shields.io/badge/Status-In%20Development-orange?style=flat-square)
![DOF](https://img.shields.io/badge/DOF-5--Axis-blue?style=flat-square)
![Controller](https://img.shields.io/badge/Controller-Raspberry%20Pi%20Pico-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)

---

## 📸 The Machine
<img src="https://github.com/idkjashan/Robotic-arm_3d-printer/blob/main/media/assembly.jpeg" alt="Assembled Robotic Arm" style="width: 30%;">
*Fully assembled arm — rotating platform, dual shoulder actuators, coaxial forearm drive, and distal wrist/extruder assembly.*

---

## 💡 Motivation

While printing structural parts for other robotics and drone projects, a key limitation of conventional FDM printing became impossible to ignore: **traditional 3-axis Cartesian printers are fundamentally "2.5D" machines.** They deposit material exclusively in horizontal layers, which introduces two chronic problems:

- **Anisotropic weakness** — layer boundaries in the Z-axis are always the weakest plane, regardless of the load path in the final part.
- **Wasteful support structures** — overhanging geometry requires sacrificial material that is discarded after printing.

**The core hypothesis:** *What if material could be deposited along arbitrary 3D curves, and the extrusion direction could be tuned locally to align with principal stress directions?*

This approach — often called **Free-Form Extrusion** or **Robotic Additive Manufacturing** — is well-established in research (e.g., wire-arc and continuous fibre printing on industrial arms), but the barrier to entry is extreme. Industrial arms from KUKA or FANUC carry price tags of tens of thousands of dollars and require proprietary offline-programming environments. Hobbyist servo-based kits lack the payload capacity to carry a heated extruder assembly.

This project addresses the gap directly: a purpose-built, low-cost 5-DOF arm designed from the outset to carry a thermoplastic extruder and execute coordinated multi-axis trajectories.

---

## 🎯 Project Goals

| Goal | Domain |
|---|---|
| Build a capable 5-axis manipulator using consumer hardware | Mechanical Engineering |
| Implement forward & inverse kinematics from first principles | Robotics / Math |
| Achieve coordinated multi-joint trajectory execution | Embedded / Motion Control |
| Enable free-form extrusion along non-planar tool-paths | Additive Manufacturing |
| Document a reproducible, low-cost platform for research | Open Hardware |

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         HOST / PLANNING                         │
│        Tool-path Generator → IK Solver → Trajectory Planner    │
│                    (Python — in development)                    │
└────────────────────────────┬────────────────────────────────────┘
                             │ Serial / USB (G-code / step cmds)
┌────────────────────────────▼────────────────────────────────────┐
│                   RASPBERRY Pi PICO (RP2040)                    │
│    Step/Dir signal generation · Homing logic · Feedrate ctrl   │
└──────┬──────────┬──────────┬──────────┬──────────┬─────────────┘
       │          │          │          │          │
   TB6600     TB6600     TB6600     DRV8825    DRV8825
  (Base Yaw) (Shoulder) (Elbow)   (Wrist R)  (Extruder)
       │          │          │          │          │
   NEMA 17    NEMA 17    NEMA 17   Ender Stp  Ender Stp
       │          │          │
  Pulley+   Compound   Coaxial
  17mm shaft  Belt Rx   Hollow Shaft
```

**Physical stack:** Aluminium T-slot open frame → 3D-printed structural links → coaxial shaft drive system → distal wrist → 3D-pen extruder end-effector.

---

## ⚙️ Hardware Specification

### Mechanical

| Parameter | Value |
|---|---|
| Degrees of Freedom | 5 active axes |
| Structural frame | 20×20 Al T-slot extrusions + high-infill PLA+/PETG links |
| Base DOF | Full 360° yaw — NEMA 17 → pulley → 17 mm central shaft + thrust bearing |
| Shoulder DOF | Pitch — NEMA 17 → compound belt reduction (20T→80T→24T→80T), 6→8 mm shaft |
| Elbow DOF | Pitch — independent coaxial 12 mm hollow shaft, compound belt (20T→80T→36T→80T) |
| Wrist DOF | Roll/feed — Creality Ender steppers at distal end, split half-shaft |
| Transmission | GT2 timing belts (6 mm), PLA/PETG pulleys (aluminium upgrade pending) |
| End-effector | Disassembled 3D-pen mechanism (Bowden-style thermoplastic extruder) |

> **Coaxial drive insight:** The shoulder and elbow are actuated by two concentric shafts — an 8 mm solid shaft (shoulder) running inside a 12 mm hollow shaft (elbow). This keeps both motors fixed on the rotating platform, eliminating the need to carry actuator mass at the elbow joint, dramatically improving the effective payload-to-weight ratio.

### Electronics & Control

| Component | Role |
|---|---|
| Raspberry Pi Pico (RP2040) | Real-time step/direction pulse generation |
| 3× TB6600 Stepper Drivers | High-current drive for NEMA 17s (base, shoulder, elbow) |
| 2× DRV8825 Drivers | Low-current drive for Creality Ender steppers (wrist, extruder) |
| 3× NEMA 17 Steppers | Base yaw + shoulder pitch + elbow pitch |
| 2× Creality Ender Steppers | Wrist actuation + filament feed |
| DC Bench Supply | Current power source (regulated PSU planned) |

---

## 🔩 Mechanical Design Highlights

### Base Assembly
A rigid open-frame constructed from four vertical 20×20 Al T-slot extrusions, capped with PLA top/bottom plates. A NEMA 17 mounted on a cross-pillar drives a central 17 mm shaft via a GT2 belt-pulley. A thrust bearing at the shaft base absorbs the full axial load of the arm, ensuring smooth yaw rotation.

### Rotating Platform
A high-infill PLA+ disc keyed to the central shaft via a D-profile bore. The platform carries both the shoulder and elbow NEMA 17 motors — keeping actuator mass close to the base and minimising the inertia seen by the yaw motor.

### Coaxial Shoulder / Elbow Drive
The most mechanically complex sub-assembly: independent torque is transmitted to two separate links through concentric shafts. Split-clamp D-profile couplings allow rigid engagement without set screws, enabling disassembly for maintenance.

### Compound Belt Reductions
Both shoulder and elbow use a two-stage belt reduction to multiply available torque:
- **Shoulder:** 20T → 80T (4:1) then 24T → 80T (3.33:1) → **overall ~13.3:1**
- **Elbow:** 20T → 80T (4:1) then 36T → 80T (2.22:1) → **overall ~8.9:1**

### Wrist & End-Effector
Creality Ender stepper motors are positioned at the distal end of the forearm to minimise link mass. A custom split half-shaft couples the wrist motor to the 3D-pen extruder assembly, which serves as the current end-effector for extrusion testing.

*→ Full CAD files available in [`/design`](./design)*

---

## 💻 Software & Control

### Current Implementation
- **Joint-level position control** via step/direction pulses from the Pico
- Each axis independently commanded by pulse count (open-loop)
- Python host scripts for manual joint testing and structural validation

### In Development
```
Forward Kinematics  ──►  Verified (DH parameters defined)
Inverse Kinematics  ──►  Implementation complete, testing in progress
Trajectory Planning ──►  Planned (quintic spline interpolation)
G-code Translator   ──►  Planned (slicer tool-path → joint commands)
Extrusion Sync      ──►  Planned (E-axis tied to TCP velocity)
```

### Control Architecture (Planned)
```
Slicer (non-planar tool-path)
        │
        ▼
   IK Solver (Python)
   DH Parameters → Joint angles
        │
        ▼
   Trajectory Planner
   Quintic spline interpolation
        │
        ▼ Serial
   Pico Firmware
   Real-time step generation
        │
        ▼
   5× Stepper Drivers → Joints
```

*→ Control code in [`/control`](./control)*

---

## ✅ Current Status

| Milestone | Status |
|---|---|
| Full mechanical assembly | ✅ Complete |
| Joint-level actuation & structural validation | ✅ Complete |
| Coordinated multi-joint motion testing | ✅ Complete |
| Forward kinematics model | ✅ Complete |
| Inverse kinematics pipeline | 🔄 Testing |
| End-effector (extruder) integration | ⏳ Pending |
| Trajectory planning & G-code translation | ⏳ Planned |
| Non-planar print test | ⏳ Planned |

---

## ⚠️ Known Limitations & Roadmap

**Mechanical (near-term fixes):**
- [ ] Replace PETG pulleys with aluminium pulleys — PETG deforms under sustained belt tension
- [ ] Upgrade 6 mm GT2 belt to 10 mm for higher torque capacity
- [ ] Re-machine 8 mm D-shaft (current shaft has dimensional error from manual machining)
- [ ] Complete wiring and integration of end-effector stepper

**Software (summer focus):**
- [ ] Finalize and validate IK solver across full workspace
- [ ] Implement quintic trajectory interpolation
- [ ] Build G-code → joint-space translator
- [ ] Synchronise extrusion rate with TCP velocity

**Longer term:**
- [ ] Add encoders for closed-loop position feedback
- [ ] Investigate continuous fibre reinforcement paths
- [ ] Develop custom slicer plugin for non-planar tool-path generation

> **Timeline:** Mechanical work resumes post-summer (August). Software development is active through the summer break.

---

## 📁 Repository Structure

```
robotic-arm-3d-printer/
├── design/              # CAD files (Fusion 360 / STEP)
│   ├── base_assembly/
│   ├── rotating_platform/
│   ├── coaxial_drive/
│   └── wrist_effector/
├── control/             # Firmware & kinematics code
│   ├── pico_firmware/   # RP2040 step generation
│   ├── kinematics/      # FK/IK Python scripts
│   └── trajectory/      # Planner (in development)
├── media/               # Photos, videos, CAD renders
└── README.md
```

---

## 🧠 Key Learning Outcomes

This project has been a hands-on study in:
- **Manipulator kinematics** — deriving and implementing DH parameter models from a physical mechanism
- **Mechanical power transmission** — designing compound belt reductions and coaxial shaft systems with real torque budgets
- **Embedded systems** — real-time pulse generation on bare-metal RP2040, stepper driver tuning
- **Systems integration** — bridging mechanical design, electronics, and software into a single functional platform

---

## 👤 Author

**[Jashan]**
---

*This project is actively in development and is currently on hold due to summer vacations. Feedback, collaboration, and questions are welcome.*
