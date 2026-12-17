from datetime import date, timedelta

import pandas as pd
import requests

BASE = "EUR"
END = date.today()
START = END - timedelta(days=365)


def download_rates() -> pd.DataFrame:
    url = f"https://api.frankfurter.app/{START}..{END}"
    resp = requests.get(
        url,
        params={"from": BASE, "to": ",".join(SYMBOLS)},
        timeout=15,
    )
    resp.raise_for_status()
    data = resp.json().get("rates", {})

    rows = []
    for day, rates in sorted(data.items()):
        rows.append(
            {
                "date": day,
                "USD": rates.get("USD"),
                "GBP": rates.get("GBP"),
            }
        )
    return pd.DataFrame(rows).dropna()


def main() -> None:
    try:
        df = download_rates()
        df.to_csv("analysis/rates.csv", index=False)
        print(f"Сохранено {len(df)} строк в analysis/rates.csv")
    except Exception as exc:  # noqa: BLE001
        print(f"Ошибка загрузки данных: {exc}")


if __name__ == "__main__":
    main()