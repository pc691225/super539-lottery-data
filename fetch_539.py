
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta

SOURCES = [
    {
        "name": "今彩539最近20期",
        "url": "https://life.penguindriver.com/api/lottery/daily539"
    },
    {
        "name": "最新彩券開獎資料",
        "url": "https://life.penguindriver.com/api/lottery/latest"
    }
]

def test_source(source):
    print("\n==========", source["name"], "==========")
    print("網址：", source["url"])

    request = urllib.request.Request(
        source["url"],
        headers={
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 Super539-Test/1.0"
        }
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=30
        ) as response:

            status = response.status
            body = response.read().decode("utf-8")

            print("HTTP 狀態：", status)
            print("回應長度：", len(body))

            try:
                data = json.loads(body)
                print("JSON 格式：正常")
                print("JSON 完整內容：")
                print(json.dumps(
                    data,
                    ensure_ascii=False,
                    indent=2
                )[:6000])

            except json.JSONDecodeError:
                print("JSON 格式：異常")
                print("回應內容：", body[:1000])

    except urllib.error.HTTPError as error:
        print("HTTP 錯誤：", error.code)
        print(error.read().decode(
            "utf-8", errors="replace"
        )[:1000])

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
