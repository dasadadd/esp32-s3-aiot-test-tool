import argparse
from pathlib import Path


EXPECTED_KEYWORDS = [
    "AfeWakeWord",
    "AFE Version",
    "Audio detection task started",
    "AudioCodec: Set output enable to true",
    "AudioCodec: Set input enable to true",
]


ERROR_KEYWORDS = [
    "Guru Meditation",
    "ESP_ERR",
    "assert failed",
    "LoadProhibited",
    "StoreProhibited",
    "abort()",
    "Stack smashing",
]


def read_log_file(log_path: Path) -> str:
    """
    读取日志文件内容。
    """
    with open(log_path, "r", encoding="utf-8", errors="replace") as file:
        return file.read()


def check_keywords(log_text: str, keywords: list[str]) -> list[str]:
    """
    检查日志中出现了哪些关键词。
    """
    found_keywords = []

    for keyword in keywords:
        if keyword in log_text:
            found_keywords.append(keyword)

    return found_keywords


def print_result(
    log_path: Path,
    expected_found: list[str],
    error_found: list[str],
) -> None:
    """
    打印测试结果。
    """
    print("=" * 60)
    print("ESP32-S3 Serial Log Parse Result")
    print("=" * 60)
    print(f"Log file: {log_path}")
    print()

    print("[Expected keywords found]")
    for keyword in expected_found:
        print(f"  [OK] {keyword}")

    print()

    print("[Error keywords found]")
    if error_found:
        for keyword in error_found:
            print(f"  [ERROR] {keyword}")
    else:
        print("  No error keywords found.")

    print()

    if len(expected_found) == len(EXPECTED_KEYWORDS) and not error_found:
        print("Final Result: PASS")
    else:
        print("Final Result: FAIL")

    print("=" * 60)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Parse ESP32-S3 serial log and check keywords"
    )

    parser.add_argument(
        "--log",
        required=True,
        help="Path to log file"
    )

    args = parser.parse_args()

    log_path = Path(args.log)

    if not log_path.exists():
        print(f"[ERROR] Log file not found: {log_path}")
        return

    log_text = read_log_file(log_path)

    expected_found = check_keywords(log_text, EXPECTED_KEYWORDS)
    error_found = check_keywords(log_text, ERROR_KEYWORDS)

    print_result(log_path, expected_found, error_found)


if __name__ == "__main__":
    main()