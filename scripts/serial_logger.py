import argparse
import datetime
from pathlib import Path

import serial
# 导入串口库。没有它，Python 不知道怎么操作 COM11。

#python中的def相当于python的方法，只不过是def来表示
def create_log_file(log_dir: Path, test_name: str) -> Path:
    """
    创建日志文件路径。
    例如：logs/2026-06-09_153012_boot_test.log
    """
    log_dir.mkdir(parents=True, exist_ok=True)

    now = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    filename = f"{now}_{test_name}.log"

    return log_dir / filename


def read_serial_and_save(port: str, baudrate: int, log_path: Path) -> None:
    """
    连接串口，读取 ESP32-S3 输出，并保存到日志文件。
    """
    print(f"[INFO] Opening serial port: {port}, baudrate: {baudrate}")
    print(f"[INFO] Log will be saved to: {log_path}")
    print("[INFO] Press Ctrl+C to stop.\n")

    #with serial.Serial(...) as ser 打开串口。 ser 就代表这个已经打开的串口对象。

    try:
        with serial.Serial(port=port, baudrate=baudrate, timeout=1) as ser:
            with open(log_path, "w", encoding="utf-8") as log_file:
                while True:    #一直循环读取串口。因为 ESP32-S3 的日志是持续输出的。
                    raw_line = ser.readline()

                    if not raw_line:
                        continue

                    line = raw_line.decode(errors="replace").rstrip()

                    print(line)

                    log_file.write(line + "\n")
                    log_file.flush()

    except KeyboardInterrupt:
        print("\n[INFO] Serial logging stopped by user.")

    except serial.SerialException as e:
        print(f"[ERROR] Serial port error: {e}")

    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="ESP32-S3 serial log collector"
    )

    parser.add_argument(
        "--port",
        required=True,
        help="Serial port, for example COM11"
    )

    parser.add_argument(
        "--baudrate",
        type=int,
        default=115200,
        help="Serial baudrate, default is 115200"
    )

    parser.add_argument(
        "--test-name",
        default="manual_test",
        help="Test name used in log filename"
    )

    args = parser.parse_args()

    project_root = Path(__file__).resolve().parents[1]
    log_dir = project_root / "logs"
    log_path = create_log_file(log_dir, args.test_name)

    read_serial_and_save(args.port, args.baudrate, log_path)


if __name__ == "__main__":
    main()