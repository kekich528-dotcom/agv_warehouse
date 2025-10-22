import rclpy, random, math
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped

class Dispatcher(Node):
    def __init__(self):
        super().__init__('agv_dispatcher')
        self.pub = self.create_publisher(PoseStamped, '/goal_pose', 10)
        self.timer = self.create_timer(5.0, self.send_random_goal)
        self.get_logger().info('AGV dispatcher: sending random goals each 5s')

    def send_random_goal(self):
        x = random.uniform(-2.0, 2.0)
        y = random.uniform(-2.0, 2.0)
        yaw = random.uniform(-3.14, 3.14)
        msg = PoseStamped()
        msg.header.frame_id = 'map'
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.pose.position.x = x
        msg.pose.position.y = y
        msg.pose.orientation.z = math.sin(yaw/2.0)
        msg.pose.orientation.w = math.cos(yaw/2.0)
        self.pub.publish(msg)
        self.get_logger().info(f'Goal -> x={x:.2f}, y={y:.2f}, yaw={yaw:.2f}')

def main():
    rclpy.init()
    node = Dispatcher()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()
