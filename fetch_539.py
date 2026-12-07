
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta

API_URL = (
    "https://api.taiwanlottery.com/"
    "TLCAPIWeB/Lottery/Daily539Result"
)

def main():
    taiwan_time = datetime.now(
        timezone(timedelta(hours=8))
    )

    month = taiwan_time.strftime("%Y-%m")

    url = (
        API_URL
        + "?period&month="
        + month
        + "&pageNum=1&pageSize=100"
    )

    print("測試時間：", taiwan_time.isoformat())
    print("查詢網址：", url)

    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0"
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

            data = json.loads(body)

            records = data.get(
                "content", {}
            ).get("daily539Res", [])

            if not isinstance(records, list):
                raise RuntimeError("開獎資料格式錯誤")

            print("取得筆數：", len(records))

            for record in records[:5]:
                print({
                    "date": record.get("lotteryDate"),
                    "numbers": record.get("drawNumberSize")
                })

            if not records:
                raise RuntimeError("API 沒有回傳開獎紀錄")

            print("測試成功：GitHub 已取得官方開獎資料")

    except urllib.error.HTTPError as error:
        print("HTTP 錯誤：", error.code)
        print(error.read().decode("utf-8", errors="replace")[:500])
        raise

    except Exception as error:
        print("測試失敗：", str(error))
        raise

if __name__ == "__main__":
    main()

