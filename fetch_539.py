
import re
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta

SOURCES = [
    {
        "name": "PenguinDriver 今彩539 API",
        "url": "https://life.penguindriver.com/api/lottery/daily539"
    },
    {
        "name": "Star539 今彩539開獎頁面",
        "url": "https://star539.com/games/daily539"
    }
]


def test_source(source):
    print("\n==========", source["name"], "==========")
    print("網址：", source["url"])

    request = urllib.request.Request(
        source["url"],
        headers={
            "Accept": "application/json,text/html,*/*",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
        }
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read().decode(
                "utf-8", errors="replace"
            )

            print("HTTP 狀態：", response.status)
            print("回應長度：", len(body))
            print("Content-Type：", response.headers.get("Content-Type"))

            # 找出頁面中出現的日期
            dates = re.findall(
                r"20\d{2}[-/]\d{1,2}[-/]\d{1,2}",
                body
            )

            unique_dates = list(dict.fromkeys(dates))

            print("\n找到的日期（最多列出30筆）：")
            for date in unique_dates[:30]:
                print(date)

            # 檢查我們已知的近期開獎日期
            print("\n近期日期是否存在：")
            for date in [
                "2026-12-05",
                "2026-12-04",
                "2026-12-03",
                "2026-12-02",
                "2026-12-01"
            ]:
                print(date, "：", "有" if date in body else "沒有")

            print("\n回應內容前5000字：")
            print(body[:5000])

    except urllib.error.HTTPError as error:
        print("HTTP 錯誤：", error.code)
        print(error.read().decode(
            "utf-8", errors="replace"
        )[:1500])

    except Exception as error:
        print("連線失敗：", str(error))


def main():
    taiwan_time = datetime.now(
        timezone(timedelta(hours=8))
    )

    print("Super539 第三方資料來源測試")
    print("台灣時間：", taiwan_time.isoformat())
    print("本次只測試，不寫入任何資料")

    for source in SOURCES:
        test_source(source)


if __name__ == "__main__":
    main()
