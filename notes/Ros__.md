# ROS 2 Practice — essential notes

Repo topic: `Ros__` · 18 lessons · full lessons live in that repo.

## Topics
- **1. ROS 2 mental model: nodes, topics, services** — DDS pub/sub decoupling sensors from consumers.
  - Real-world: A robot whose camera node swaps without touching planning code.
- **2. Workspaces, colcon and package layout** — ament_cmake/ament_python builds and overlay sourcing.
  - Real-world: Team repos where every PC builds identically.
- **3. Topics and message types** — Publish/subscribe QoS, custom messages and bandwidth budgets.
  - Real-world: Lidar streams throttled so the planner never starves.
- **4. Services and actions** — Request/response vs long-running goals with feedback/cancel.
  - Real-world: Arm motions reporting progress and cancellable mid-move.
- **5. TF2 transforms** — Frame trees, timestamps and extrapolation pitfalls.
  - Real-world: Sensor fusion where a stale transform silently corrupts maps.
- **6. Launch files and parameters** — Composable launches, YAML params and namespacing.
  - Real-world: One launch file bringing up sim or real hardware identically.
- **7. rqt and debugging tools** — Graph introspection, topic echo/hz and bag inspection.
  - Real-world: Field debugging a robot that 'works on the bench only'.
- **8. rosbag2 record/playback** — Deterministic replays of field failures on the bench.
  - Real-world: Reproducing a once-a-week navigation bug on demand.
- **9. URDF/xacro robot description** — Links/joints, inertial tags and hardware sim parity.
  - Real-world: Digital twins whose mass properties match the physical arm.
- **10. Navigation2 basics** — Costmaps, planners and lifecycle nodes survey.
  - Real-world: Warehouse AMRs sharing one nav stack across chassis.
- **11. rviz2 visualisation** — Displays for scans, paths and TF — reading a scene at a glance.
  - Real-world: Operators verifying perception before every field test.
- **12. Gazebo/Ignition simulation** — Worlds, plugins and sim-to-real gaps checklist.
  - Real-world: Testing collisions in sim before bending real hardware.
- **13. Lifecycle nodes and managed bringup** — Configure/activate/shutdown states for reliable startups.
  - Real-world: Robots that never drive on half-initialised perception.
- **14. Real-time and QoS tuning** — Reliability/durability/deadline policies per topic.
  - Real-world: Control loops at 100Hz without jitter-induced crashes.
- **15. Testing ROS nodes (launch_testing)** — On-node tests, fake publishers and CI without hardware.
  - Real-world: Regression gates for perception thresholds in CI.
- **16. Security for ROS 2 (SROS2/DDS-Security)** — Authenticated participants, encrypted transport trade-offs.
  - Real-world: A fleet robot refusing commands from unknown laptops.
- **17. Micro-ROS survey** — Constrained-device agents and serial/WiFi transports.
  - Real-world: Bare-metal motor controllers inside a ROS graph.
- **18. Capstone: simulated line-follower robot** — Sim world + perception node + controller + bagged tests.
  - Real-world: An end-to-end ROS 2 project, sim-verified and documented.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
