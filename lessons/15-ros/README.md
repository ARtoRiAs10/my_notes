# Notes — ROS 2 Practice

## Subtopics
- ROS 2 mental model: nodes, topics, services
- Workspaces, colcon and package layout
- Topics and message types
- Services and actions
- TF2 transforms
- Launch files and parameters
- rqt and debugging tools
- rosbag2 record/playback
- URDF/xacro robot description
- Navigation2 basics
- rviz2 visualisation
- Gazebo/Ignition simulation
- Lifecycle nodes and managed bringup
- Real-time and QoS tuning
- Testing ROS nodes (launch_testing)
- Security for ROS 2 (SROS2/DDS-Security)
- Micro-ROS survey
- Capstone: simulated line-follower robot

## Code example
See the `Ros__` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- ROS 2 mental model: nodes, topics, services: A robot whose camera node swaps without touching planning code.
- Workspaces, colcon and package layout: Team repos where every PC builds identically.
- Topics and message types: Lidar streams throttled so the planner never starves.
- Services and actions: Arm motions reporting progress and cancellable mid-move.
- TF2 transforms: Sensor fusion where a stale transform silently corrupts maps.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

ROS 2 Practice
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using ROS 2 Practice. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

