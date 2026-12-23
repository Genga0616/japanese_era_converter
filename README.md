# japanese_era_converter

西暦（`Int32`）を受け取り、和暦（`String`）に変換して配信する ROS 2 パッケージです。明治（1868年）から令和（2019年以降）に対応しています。

## ノードとトピック

### `era_converter_node`

西暦の整数を受け取り、対応する和暦の文字列へ変換してパブリッシュします。対応範囲外の年が入力された場合は `未対応の年です: <西暦>` を返します。

| 種別 | トピック名 | メッセージ型 | 内容 |
| --- | --- | --- | --- |
| Subscribe | `/western_year` | `std_msgs/msg/Int32` | 変換したい西暦（例: `2026`） |
| Publish | `/japanese_era` | `std_msgs/msg/String` | 変換後の和暦（例: `令和8年`） |

## 動作環境

- OS: Ubuntu 24.04
- ROS 2: Jazzy Jalisco

## インストールとビルド

```bash
$ cd ~/ros2_ws/src
$ git clone https://github.com/Genga0616/japanese_era_converter.git
$ cd ~/ros2_ws
$ colcon build --packages-select japanese_era_converter
$ source install/setup.bash
```

## 使い方

1. ノードを起動します。

```bash
$ ros2 run japanese_era_converter era_converter_node
```

2. 別のターミナルで出力トピックを監視します。

```bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic echo /japanese_era
```

3. さらに別のターミナルから西暦をパブリッシュします。

```bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic pub --once /western_year std_msgs/msg/Int32 "{data: 2026}"
```

出力例:

```text
data: 令和8年
```

## テスト

```bash
$ cd ~/ros2_ws
$ colcon test --packages-select japanese_era_converter --event-handlers console_direct+
$ colcon test-result --verbose
```

## ライセンス

このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。

© 2026 Genga Ueda
