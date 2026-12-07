"""Gorev 3b: /turtle1/pose mesajlarini CSV'ye yazan abone dugum.
Bu dosyayi ros2_ws/src/fishida_egitim/fishida_egitim/ icine kopyalayin."""
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose


class PozKaydedici(Node):

    def __init__(self):
        super().__init__('poz_kaydedici')
        self.declare_parameter('dosya', 'poz_kaydi.csv')
        ad = self.get_parameter('dosya').value
        self.f = open(ad, 'w')
        self.f.write('t_s,x,y,theta,v,w\n')
        self.t0 = None
        self.n = 0
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.geldi, 10)
        self.get_logger().info(f'Kayit dosyasi: {ad}')

    def geldi(self, msg):
        t = self.get_clock().now().nanoseconds * 1e-9
        if self.t0 is None:
            self.t0 = t
        self.f.write(
            f'{t - self.t0:.3f},{msg.x:.4f},{msg.y:.4f},{msg.theta:.4f},'
            f'{msg.linear_velocity:.4f},{msg.angular_velocity:.4f}\n'
        )
        self.n += 1
        if self.n % 100 == 0:
            self.f.flush()
            self.get_logger().info(f'{self.n} satir kaydedildi')

    def kapat(self):
        self.f.close()
        self.get_logger().info(f'Toplam {self.n} satir, dosya kapatildi')


def main(args=None):
    rclpy.init(args=args)
    node = PozKaydedici()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.kapat()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
