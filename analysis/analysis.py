import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats


def load_and_prepare(path: str = "analysis/rates.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    print("Исходные данные:", df.shape)
    print(df.head())

    df["date"] = pd.to_datetime(df["date"])
    df = df.dropna()
    print("После очистки:", df.shape)
    print(df.describe())
    return df


def make_plots(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    axes[0].plot(df["date"], df["USD"], color="blue")
    axes[0].set_title("Курс EUR/USD")
    axes[0].set_xlabel("Дата")
    axes[0].set_ylabel("USD")
    axes[0].tick_params(axis="x", rotation=30)

    axes[1].plot(df["date"], df["GBP"], color="green")
    axes[1].set_title("Курс EUR/GBP")
    axes[1].set_xlabel("Дата")
    axes[1].set_ylabel("GBP")
    axes[1].tick_params(axis="x", rotation=30)

    axes[2].scatter(df["USD"], df["GBP"], s=8, alpha=0.5, color="red")
    axes[2].set_title("USD vs GBP")
    axes[2].set_xlabel("EUR/USD")
    axes[2].set_ylabel("EUR/GBP")

    plt.tight_layout()
    plt.savefig("analysis/plots.png", dpi=120)
    plt.show()
    print("Графики сохранены: analysis/plots.png")


def test_hypothesis(df: pd.DataFrame) -> None:
    r, p = stats.pearsonr(df["USD"], df["GBP"])
    print(f"\nКорреляция Пирсона: r = {r:.3f}, p-value = {p:.3e}")

    alpha = 0.05
    if p < alpha:
        print("H0 отвергается: корреляция статистически значима.")
    else:
        print("H0 не отвергается: значимой корреляции нет.")


def main() -> None:
    try:
        df = load_and_prepare()
        make_plots(df)
        test_hypothesis(df)
    except FileNotFoundError:
        print(
            "Файл analysis/rates.csv не найден. "
            "Сначала запусти: python analysis/download_data.py"
        )
    except Exception as exc:
        print(f"Ошибка анализа: {exc}")


if __name__ == "__main__":
    main()