# ESP32-S3 AIoT 设备测试报告

## 1. 测试基本信息

- 测试时间：2026-06-10 16:23:27
- 测试对象：ESP32-S3 AIoT 语音交互终端
- 日志文件：logs\2026-06-09_202621_boot_test.log
- 测试结论：PASS

## 2. 测试目标

验证 ESP32-S3 设备启动、音频初始化、唤醒词模型加载、AudioCodec 输入输出等关键日志是否正常出现。

## 3. 测试步骤

1. 使用 USB 连接 ESP32-S3 开发板。
2. 运行 serial_logger.py 采集串口日志。
3. 按下开发板 RST 键，采集启动日志。
4. 使用 log_parser.py 分析日志关键词。
5. 生成 Markdown 测试报告。

## 4. 关键验证点

- AfeWakeWord 日志出现
- AFE Version 日志出现
- Audio detection task started 日志出现
- AudioCodec input enable 日志出现
- AudioCodec output enable 日志出现
- 未发现严重异常关键词

## 5. 异常关键词说明

V1 版本重点扫描以下严重异常：

- Guru Meditation
- ESP_ERR
- assert failed
- LoadProhibited
- StoreProhibited
- abort()
- Stack smashing

## 6. 问题记录

初版曾将 timeout 作为强异常关键词，导致 WiFi 配网等待日志被误判为 FAIL。后续根据日志上下文，将 timeout 从强异常关键词中移除，避免误判。

## 7. 项目结论

本次测试完成 ESP32-S3 串口日志采集、日志关键词解析、异常关键词扫描和 Markdown 报告生成，形成 V1 版本测试闭环。
