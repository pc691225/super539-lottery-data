
import json
import re
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta
from html.parser import HTMLParser


SOURCES = [
    {
        "name": "星彩網今彩539",
        "url": "https://star539.com/games/daily539"
    },
    {
        "name": "H8今彩539",
        "url": "https://demo.h8.com.tw/web/daily539.jhtml"
    },
    {
        "name": "企鵝資料API",
        "url": "https://life.penguindriver.com/api/lottery/daily539"
    }
]


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        text = data.strip()
        if text:
            self.parts.append(text)

    def get_text(self):
        return "\n".join(self.parts)


def test_source(source):
    print("\n" + "=" * 60)
    print(source["name"])
    print("網址：", source["url"])

    request = urllib.request.Request(
        source["url"],
        headers={
            "Accept": "text/html,application/json",
            "User-Agent": "Mozilla/5.0 Super539-Test/1.0"
        }
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=30
        ) as response:

            body = response.read().decode(
                "utf-8",
                errors="replace"
            )

            print("HTTP 狀態：", response.status)
            print("回應長度：", len(body))

            if "application/json" in response.headers.get(
                "Content-Type", ""
            ) or body.lstrip().startswith("{"):

                try:
                    data = json.loads(body)
                    print("資料格式：JSON")
                    print(
                        json.dumps(
                            data,
                            ensure_ascii=False,
                            indent=2
                        )[:8000]
                    )
                except json.JSONDecodeError:
                    print("JSON解析失敗")
                    print(body[:3000])

            else:
                parser = TextExtractor()
                parser.feed(body)
                text = parser.get_text()

                print("資料格式：HTML")
                print("擷取後文字：")

                lines = [
                    line.strip()
                    for line in text.splitlines()
                    if line.strip()
                ]

                # 優先顯示最近日期附近的資料
                matched = []
                for i, line in enumerate(lines):
                    if re.search(
                        r"2026[-/年]12[-/月]0?[1-5日]",
                        line
                    ):
                        start = max(0, i - 2)
                        end = min(len(lines), i + 8)
                        matched.extend(lines[start:end])

                if matched:
                    print("\n".join(matched[:150]))
                else:
                    print("\n".join(lines[:180]))

    except urllib.error.HTTPError as error:
        print("HTTP 錯誤：", error.code)
        print(
            error.read().decode(
                "utf-8",
                errors="replace"
            )[:2000]
        )

    except Exception as error:
        print("連線失敗：", str(error))


def main():
    taiwan_time = datetime.now(
        timezone(timedelta(hours=8))
    )

    print("Super539 第三方資料來源連線測試")
    print("台灣時間：", taiwan_time.isoformat())
    print("本次只測試，不寫入任何資料")

    for source in SOURCES:
        test_source(source)


if __name__ == "__main__":
    main()
