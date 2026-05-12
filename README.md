# Robotic-arm\_3d-printer

A Project Overview

A custom-designed 5-axis robotic arm developed for studying robotic manipulation, actuator integration, motion control with flavour of additive manufacturing.

Currently The project includes complete CAD design, mechanical assembly, actuator integration, and preliminary joint-level motion control.



B MOTIVATION:

Some wild idea while 3d printing parts for robots/drones: traditional 3-axis Cartesian printers are inherently limited by their "2.5D" nature—depositing material only on the horizontal

plane. This leads to anisotropic weaknesses in the Z-axis and the frequent need for wasteful support

structures. what if i could make it extrude from any direction and along any curve so that i am not restricted to the mechanical property in one direction instead vary the direction at specific parts as i need it. Robotic arm-based printing, or "Free-form Extrusion," offers the ability to deposit material

along complex 3D curves, vastly improving the mechanical properties of printed parts.

Despite these advantages, the barrier to entry remains high. Industrial robotic arms like those from KUKA

or FANUC cost tens of thousands of dollars and require specialized software. Hobbyist kits, on the other

hand, often lack the payload capacity to carry a heated extruder assembly. This project addresses this gap

by engineering a specialized arm from the ground up using consumer-grade 3D printing and off-the-shelf

electronics.

therefore primary goal is  to produce a machine capable of sophisticated motion control and material extrusion.

understanding manipulator kinematics

embedded robotics

motion systems





C system architecture:(INCLUDE FLOW CHARTS or suggest what to add here)

Body :Open-frame aluminium extrusions + 3D-printed links/parts

DOF:5 active axes (Yaw + Shoulder + Elbow +

Wrist)

Actuators :3× NEMA 17 + 2×Creality Ender steppers

Materials:PLA+, PETG, Aluminum T-slots

Transmission:Pulleys, timing belts, coaxial shafts

Controller:Raspberry Pi Pico + TB6600 Drivers + DRV8825 drivers

End-Effector :currently Testing with Dismantled 3D printing pen extruder

Power: Currently directly powering with dc bench



D. Mechanical Design Overview:



Base Assembly

PLA bottom+top plates, 4 vertical Al T-slots, NEMA 17 on cross-pillar, 17mm central 

shaft with thrust bearing.

Rotating Platform

High-infill PLA+, D-profile keyed to central shaft, mounts two NEMA 17 motors for 

pitch control

BASE YAW DOF:Full 360° rotation of the entire 

arm about the vertical central 

axis. Driven by NEMA 17 via 

pulley + 17mm central shaft



Shoulder \& Elbow

Coaxial shaft system: 8mm (shoulder) inside 12mm hollow (elbow). Belt-pulley 

torque multiplication. Split-clamp D-profiles



DOF Shoulder Pitch

Up/down articulation of the 

upper arm link. Driven by NEMA 

17 via compound(20t to 80t then 24t to 80t) 6mm → 8mm shaft dia

shaft pulley reduction.



DOF Elbow Pitch

Flexion/extension of the 

forearm link. Driven by coaxial 

12mm hollow shaft, 

independent of shoulder.

compound pulley system (20t to 80t then 36t to 80t)



DOF Wrist \& End-Effector

Creality Ender steppers at distal end. Custom split half-shaft. 3D pen feed 

mechanism as extruder.

Drives the extrusion feed 

mechanism (3D pen 

components). Controlled by 

Creality Ender stepper at distal 

end.



for detailed mechanical design:(insert link of design folder in this repo)



E. Current Capabilities:

Completed assembly: used self designed custom arm cad model to build realife working model.

performed joint-level actuation to check moment of each link to ensure structural validation and validate theortical models

coordinated motion testing with each joint.



F. Current Limitations and Planned Work:

needs aluminium pulley instead of petg pulleys and 10mm gt2 belt instead of 6mm (pending order for delivery)

needs remachining of 8mm rod(error in d shaft machining)

IK pipeline not completed (completed testing needed)

Work on arm paused till august due to summer vacations

connection of end effector motor is not done 



G. Media

photos of real life assembled arm with different views and video

photos of cad sections views showing coaxial drive and mounting of platform to shaft

photos of real life parts of arm (unassembled)



H.cad (in design folder)

includes cad files of the parts



G.control 

Current implementation provides direct joint-level position control.

Higher-level kinematics and trajectory planning are under development.



THIS ARM IS UNDER PROCCESS OF DEVELOPMENT MECHANICAL PART MOSTLY COMPLETED WORKING ON SOFTWARE PART THROUGH OUT THE SUMMER WILL STARTING TESTING AGAIN AFTER SUMMER WITH GOALS TO IMPROVE MECHANICAL MOTIONS AND COMPLETE INTEGRATION OF SOFTWARE PARTS 





