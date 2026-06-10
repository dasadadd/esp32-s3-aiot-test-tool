# ESP32-S3 AIoT 设备测试与日志分析工具

## 项目简介

本项目是一个基于 Python 的 ESP32-S3 AIoT 设备测试与日志分析工具，用于辅助 ESP32-S3 AIoT 语音交互终端的串口日志采集、关键日志解析、异常关键词扫描和测试报告生成。

项目围绕 ESP32-S3 AIoT 语音终端的实际调试过程构建，重点覆盖设备启动、音频初始化、唤醒词模型加载、AudioCodec 输入输出、串口日志保存和 Markdown 测试报告输出等场景。

## 项目背景

在 ESP32-S3 AIoT 语音交互终端开发过程中，设备状态主要通过串口日志进行观察。人工查看日志容易遗漏关键异常，也不利于形成测试记录。

因此，本项目使用 Python 编写简单测试工具，实现以下闭环：

```text
ESP32-S3 设备
↓
串口日志输出
↓
Python 采集日志
↓
关键日志解析
↓
异常关键词扫描
↓
生成测试报告
```

## 项目功能

- 使用 pyserial 读取 ESP32-S3 串口日志
- 将串口日志保存为 `.log` 文件
- 解析日志中的关键启动与音频初始化信息
- 扫描严重异常关键词
- 输出 PASS / FAIL 判断结果
- 生成 Markdown 格式测试报告

## 项目结构

```text
esp32-s3-aiot-test-tool/
├── README.md
├── requirements.txt
├── scripts/
│   ├── serial_logger.py
│   ├── log_parser.py
│   └── report_generator.py
├── logs/
│   └── 2026-06-09_202621_boot_test.log
├── reports/
│   └── boot_test_report.md
├── test_cases/
├── docs/
└── images/
```

## 技术栈

- Python
- pyserial
- argparse
- pathlib
- datetime
- Markdown
- ESP32-S3
- ESP-IDF 串口日志

## 使用方法

### 1. 安装依赖

```bat
py -m pip install -r requirements.txt
```

### 2. 采集串口日志

```bat
py scripts\serial_logger.py --port COM11 --test-name boot_test
```

运行后按下 ESP32-S3 开发板 RST 键，采集启动日志。采集完成后按 `Ctrl + C` 停止。

日志会保存到：

```text
logs/
```

### 3. 解析日志

```bat
py scripts\log_parser.py --log logs\2026-06-09_202621_boot_test.log
```

输出示例：

```text
============================================================
ESP32-S3 Serial Log Parse Result
============================================================
Log file: logs\2026-06-09_202621_boot_test.log

[Expected keywords found]
  [OK] AfeWakeWord
  [OK] AFE Version
  [OK] Audio detection task started
  [OK] AudioCodec: Set output enable to true
  [OK] AudioCodec: Set input enable to true

[Error keywords found]
  No error keywords found.

Final Result: PASS
============================================================
```

### 4. 生成测试报告

```bat
py scripts\report_generator.py --log logs\2026-06-09_202621_boot_test.log --result PASS --output reports\boot_test_report.md
```

报告会生成到：

```text
reports/boot_test_report.md
```

## V1 版本测试点

V1 版本重点验证以下日志：

- AfeWakeWord
- AFE Version
- Audio detection task started
- AudioCodec: Set output enable to true
- AudioCodec: Set input enable to true

V1 版本扫描以下严重异常关键词：

- Guru Meditation
- ESP_ERR
- assert failed
- LoadProhibited
- StoreProhibited
- abort()
- Stack smashing

## 测试记录

本项目已完成一次 ESP32-S3 启动日志采集与解析测试。

测试结果：

```text
Final Result: PASS
```

生成文件：

```text
logs/2026-06-09_202621_boot_test.log
reports/boot_test_report.md
```

## 问题记录

初版曾将 `timeout` 作为异常关键词，导致以下正常日志被误判为 FAIL：

```text
WifiBoard: WiFi connection timeout, entering config mode
wifi:set rx beacon pti, bcn_timeout: 25000
```

后续根据日志上下文，将 `timeout` 从强异常关键词中移除，仅保留更严重的异常关键词，避免将 WiFi 配网等待和底层参数日志误判为设备故障。

## 项目成果

本项目完成了 ESP32-S3 AIoT 设备测试工具 V1 版本，实现了：

```text
串口日志采集
↓
日志文件保存
↓
关键日志解析
↓
异常关键词扫描
↓
PASS / FAIL 判断
↓
Markdown 测试报告生成
```

该项目可用于辅助 ESP32-S3 AIoT 设备调试、硬件测试记录、串口日志分析和问题复盘。