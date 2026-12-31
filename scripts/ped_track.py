#!/usr/bin/env python3
"""Step 1: track a moving pedestrian cluster from /scan, print position+velocity.
Run while robot is stationary first. Points are transformed to map frame via TF."""
import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from tf2_ros import Buffer, TransformListener
import tf2_geometry_msgs  # noqa: F401
from geometry_msgs.msg import PointStamped


class PedTrack(Node):
    def __init__(self):
        super().__init__('ped_track')
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        self.sub = self.create_subscription(LaserScan, '/scan', self.on_scan, 10)
        self.prev = None
        self.vel = (0.0, 0.0)
        self.last_print = 0.0

    def on_scan(self, msg: LaserScan):
        pts = []
        try:
            tf = self.tf_buffer.lookup_transform('map', msg.header.frame_id, rclpy.time.Time())
        except Exception:
            return
        tx, ty = tf.transform.translation.x, tf.transform.translation.y
        q = tf.transform.rotation
        yaw = math.atan2(2.0 * (q.w * q.z + q.x * q.y), 1.0 - 2.0 * (q.y * q.y + q.z * q.z))
        c, s = math.cos(yaw), math.sin(yaw)
        for i, r in enumerate(msg.ranges):
            if not math.isfinite(r) or r < msg.range_min or r > 4.0:
                continue
            a = msg.angle_min + i * msg.angle_increment
            x, y = r * math.cos(a), r * math.sin(a)
            pts.append((tx + c * x - s * y, ty + s * x + c * y))
        if not pts:
            return
        cells = {}
        for x, y in pts:
            key = (round(x / 0.25), round(y / 0.25))
            cells.setdefault(key, []).append((x, y))
        cands = []
        for members in cells.values():
            if 4 <= len(members) <= 60:
                cx = sum(p[0] for p in members) / len(members)
                cy = sum(p[1] for p in members) / len(members)
                cands.append((cx, cy, len(members)))
        if not cands:
            return
        now = self.get_clock().now().nanoseconds / 1e9
        if self.prev is not None:
            px, py, _ = self.prev
            cands.sort(key=lambda k: (k[0] - px) ** 2 + (k[1] - py) ** 2)
            cx, cy, n = cands[0]
            if math.hypot(cx - px, cy - py) > 1.0:
                self.prev = (cx, cy, now)
                return
        else:
            cands.sort(key=lambda k: abs(k[0] - 1.2))
            cx, cy, n = cands[0]
        if self.prev is not None:
            px, py, pt = self.prev
            dt = now - pt
            if dt > 0.05:
                vx, vy = (cx - px) / dt, (cy - py) / dt
                self.vel = (0.7 * self.vel[0] + 0.3 * vx, 0.7 * self.vel[1] + 0.3 * vy)
        self.prev = (cx, cy, now)
        if now - self.last_print >= 1.0:
            self.last_print = now
            speed = math.hypot(*self.vel)
            print(f'ped x={cx:.2f} y={cy:.2f} vx={self.vel[0]:.2f} vy={self.vel[1]:.2f} speed={speed:.2f} pts={n}', flush=True)


def main():
    rclpy.init()
    node = PedTrack()
    print('ped_track running, waiting for /scan ...', flush=True)
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
