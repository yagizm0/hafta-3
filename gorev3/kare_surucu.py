"""Gorev 3a (BASLANGIC): kaplumbagaya geri beslemesiz kare cizdiren yayinci dugum.
Bu dosyayi ros2_ws/src/fishida_egitim/fishida_egitim/ icine kopyalayin.
'# TODO' yerlerini doldurun."""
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
        # TODO 1: /turtle1/cmd_vel topic'ine Twist yayinlayan bir publisher olusturun (kuyruk 10).
        self.pub = None
        self.dt = 0.1                               # 10 Hz
        # TODO 2: her self.dt saniyede self.adim'i cagiran bir timer olusturun.
        self.asama = 'ileri'                        # 'ileri' ya da 'don'
        self.gecen = 0.0                            # bu asamada gecen sure (s)
        self.kenar_no = 0                           # biten kenar sayisi

    def adim(self):
        kenar = self.get_parameter('kenar').value
        hiz = self.get_parameter('hiz').value
        donus_hizi = self.get_parameter('donus_hizi').value
        msg = Twist()
        # TODO 3: Durum makinesi.
        #  - 4 kenar bittiyse sifir Twist yayinlayin ve cikin.
        #  - 'ileri' asamasinda kenar / hiz saniye boyunca msg.linear.x = hiz
        #  - 'don' asamasinda (pi/2) / donus_hizi saniye boyunca msg.angular.z = donus_hizi
        #  - asama bitince self.gecen = 0 yapin, asamayi degistirin, donus bitince kenar_no += 1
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
