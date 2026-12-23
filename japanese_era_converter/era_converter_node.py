# SPDX-FileCopyrightText: 2026 Genga Ueda
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, String


def convert_to_japanese_era(year: int) -> str:
    """Convert a Western year to a Japanese era string."""
    if year >= 2019:
        era_year = year - 2018
        return f'令和{era_year}年' if era_year > 1 else '令和元年'
    if year >= 1989:
        era_year = year - 1988
        return f'平成{era_year}年' if era_year > 1 else '平成元年'
    if year >= 1926:
        era_year = year - 1925
        return f'昭和{era_year}年' if era_year > 1 else '昭和元年'
    if year >= 1912:
        era_year = year - 1911
        return f'大正{era_year}年' if era_year > 1 else '大正元年'
    if year >= 1868:
        era_year = year - 1867
        return f'明治{era_year}年' if era_year > 1 else '明治元年'
    return f'未対応の年です: {year}'


class EraConverterNode(Node):
    """Subscribe to Western year and publish Japanese era."""

    def __init__(self):
        super().__init__('era_converter_node')
        self.subscription = self.create_subscription(
            Int32,
            'western_year',
            self.listener_callback,
            10,
        )
        self.publisher_ = self.create_publisher(String, 'japanese_era', 10)

    def listener_callback(self, msg: Int32):
        era_text = convert_to_japanese_era(msg.data)
        out_msg = String()
        out_msg.data = era_text
        self.publisher_.publish(out_msg)
        self.get_logger().info(f'{msg.data} -> {era_text}')


def main(args=None):
    rclpy.init(args=args)
    node = EraConverterNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
