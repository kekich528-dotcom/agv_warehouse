# AGV Warehouse Sim (stub)

Простая диспетчерская нода: каждые 5 секунд публикует случайную цель в `/goal_pose`.
Имитирует «склад» для демонстрации навигации Nav2.

## Быстрый старт
```bash
colcon build --packages-select agv_warehouse_sim
source install/setup.bash
ros2 launch agv_warehouse_sim dispatcher.launch.py
```
