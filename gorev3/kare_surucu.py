"""Gorev 3a: kaplumbagaya geri beslemesiz kare cizdiren yayinci dugum.
Bu dosyayi ros2_ws/src/fishida_egitim/fishida_egitim/ icine kopyalayin."""
import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class KareSurucu(Node):

    def __init__(self):
        super().__init__('kare_surucu')
        self.declare_parameter('kenar', 2.0)        # turtlesim birimi
        self.declare_parameter('hiz', 1.0)          # birim/s
        self.declare_parameter('donus_hizi', 1.0)   # rad/s
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.dt = 0.1                               # 10 Hz
        self.timer = self.create_timer(self.dt, self.adim)
        self.asama = 'ileri'                        # 'ileri' ya da 'don'
        self.gecen = 0.0                            # bu asamada gecen sure (s)
        self.kenar_no = 0                           # biten kenar sayisi

    def adim(self):
        kenar = self.get_parameter('kenar').value
        hiz = self.get_parameter('hiz').value
        donus_hizi = self.get_parameter('donus_hizi').value
        msg = Twist()
        if self.kenar_no >= 4:
            self.pub.publish(msg)
            return
        if self.asama == 'ileri':
            sure = kenar / hiz
            if self.gecen < sure - 1e-9:
                msg.linear.x = hiz
            else:
                self.gecen = 0.0
                self.asama = 'don'
                msg.angular.z = donus_hizi
        else:
            sure = (math.pi / 2) / donus_hizi
            if self.gecen < sure - 1e-9:
                msg.angular.z = donus_hizi
            else:
                self.gecen = 0.0
                self.asama = 'ileri'
                self.kenar_no += 1
                if self.kenar_no < 4:
                    msg.linear.x = hiz
        self.pub.publish(msg)
        self.gecen += self.dt


def main(args=None):
    rclpy.init(args=args)
    node = KareSurucu()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
