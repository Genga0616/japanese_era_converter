# SPDX-FileCopyrightText: 2026 Genga Ueda
# SPDX-License-Identifier: BSD-3-Clause

from japanese_era_converter.era_converter_node import (
    convert_to_japanese_era,
    EraConverterNode,
)
import rclpy
from std_msgs.msg import Int32, String


def test_convert_to_japanese_era():
    assert convert_to_japanese_era(2026) == '令和8年'
    assert convert_to_japanese_era(2019) == '令和元年'
    assert convert_to_japanese_era(2018) == '平成30年'
    assert convert_to_japanese_era(1989) == '平成元年'
    assert convert_to_japanese_era(1926) == '昭和元年'
    assert convert_to_japanese_era(1912) == '大正元年'
    assert convert_to_japanese_era(1868) == '明治元年'
    assert convert_to_japanese_era(1800) == '未対応の年です: 1800'


def test_node_topic_communication():
    rclpy.init()
    node = EraConverterNode()
    test_node = rclpy.create_node('test_era_converter_client')
    received = []

    pub = test_node.create_publisher(Int32, 'western_year', 10)
    sub = test_node.create_subscription(
        String,
        'japanese_era',
        lambda msg: received.append(msg.data),
        10,
    )

    try:
        for _ in range(20):
            msg = Int32()
            msg.data = 2026
            pub.publish(msg)
            rclpy.spin_once(node, timeout_sec=0.05)
            rclpy.spin_once(test_node, timeout_sec=0.05)
            if received:
                break
        assert received, 'No message received on /japanese_era'
        assert received[0] == '令和8年'
    finally:
        test_node.destroy_subscription(sub)
        test_node.destroy_publisher(pub)
        test_node.destroy_node()
        node.destroy_node()
        rclpy.shutdown()
