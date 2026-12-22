import argparse

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def parse_cli_args():
    parser = argparse.ArgumentParser(description="RIGOL waveform analyzer")

    # Positional argument (required)
    parser.add_argument(
        "filepath",
        type=str,
        help="In the CSV format",
    )
    parser.add_argument(
        "--n_bins", type=int, help="The number of windows for a chart.", default=25
    )
    parser.add_argument("-o", type=str, help="The output path for a chart imgage.")

    return parser.parse_args()


def read_sampling_time_coeff(filepath: str):
    with open(filepath, "r") as file:
        header = file.readline().strip()

        parts = header.split(",")
        start_time_seconds = float(parts[1].split("=")[1].strip())  # t0
        time_increment_seconds = float(parts[2].split("=")[1].strip())  # tInc

        return start_time_seconds, time_increment_seconds


def read_sampling_dataframe(filepath: str, sampling_time_coeff: tuple[float, float]):
    start_time_seconds, time_increment_seconds = sampling_time_coeff
    df = pd.read_csv(filepath, skiprows=1, header=None, usecols=[0], names=["CH1_V"])
    # tₙ = t₀ + (n × t_Inc)
    df["time_s"] = start_time_seconds + np.arange(len(df)) * time_increment_seconds
    df["time_us"] = df["time_s"] * 1e6
    df["CH1_mV"] = df["CH1_V"] * 1e3
    return df


def show_sampling_stats(df: pd.DataFrame, sampling_time_coeff: tuple[float, float]):
    start_time_seconds, time_increment_seconds = sampling_time_coeff
    print(
        f"Samples: {len(df)}, t0={start_time_seconds * 1e6:.2f} us, tInc={time_increment_seconds * 1e9:.2f} ns, duration={(len(df) - 1) * time_increment_seconds * 1e6:.2f} us"
    )
    print(f"Mean: {df['CH1_mV'].mean():.3f} mV ({df['CH1_V'].mean():.6f} V)")
    print(f"Median: {df['CH1_mV'].median():.3f} mV")
    print(
        f"Min: {df['CH1_mV'].min():.3f} mV, Max: {df['CH1_mV'].max():.3f} mV, p2p: {(df['CH1_mV'].max() - df['CH1_mV'].min()):.3f} mV"
    )
    print(f"Std: {df['CH1_mV'].std():.3f} mV")


def create_bin_windows(df: pd.DataFrame, n_bins: int = 25):
    """Bin into sequential windows for interactive line chart."""

    step = len(df) / n_bins
    bins = []
    for i in range(n_bins):
        start = int(np.floor(i * step))
        end = int(np.floor((i + 1) * step))
        window = df.iloc[start:end]
        if window.empty:
            continue
        bins.append(
            {
                "time_us": float(window["time_us"].mean()),
                "mean_mV": float(window["CH1_mV"].mean()),
            }
        )
    return pd.DataFrame(bins)


def plot_rigol_waveform(
    df: pd.DataFrame, n_bins: int = 25, img_output_path: str | None = None
):
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))

    # Raw waveform with mean and ±1σ envelope
    mean_mv = df["CH1_mV"].mean()
    std_mv = df["CH1_mV"].std()
    axes[0].plot(
        df["time_us"],
        df["CH1_mV"],
        color="#4C78A8",
        linewidth=0.5,
        alpha=0.75,
        label="Raw CH1",
    )
    axes[0].axhline(
        mean_mv,
        color="#1F2937",
        linestyle="--",
        linewidth=1.2,
        label=f"Mean: {mean_mv:.2f} mV",
    )
    axes[0].fill_between(
        df["time_us"],
        mean_mv - std_mv,
        mean_mv + std_mv,
        color="#1F2937",
        alpha=0.14,
        label=f"±1σ ({std_mv:.2f} mV)",
    )
    axes[0].set_title("Rigol DHO924 CH1 Raw Waveform")
    axes[0].set_xlabel("Time (µs)")
    axes[0].set_ylabel("Voltage (mV)")
    axes[0].legend(loc="upper right")

    # Binned mean trend
    binned_df = create_bin_windows(df, n_bins)
    sns.set_theme(style="whitegrid")
    sns.lineplot(
        data=binned_df,
        x="time_us",
        y="mean_mV",
        marker="o",
        color="#E45756",
        ax=axes[1],
    )
    axes[1].set_title(f"{n_bins}-Bin Mean Trend")
    axes[1].set_xlabel("Bin Center Time (µs)")
    axes[1].set_ylabel("Mean Voltage (mV)")

    fig.tight_layout()
    plt.show()
    if img_output_path:
        fig.savefig(img_output_path, dpi=150, bbox_inches="tight")


def main():
    args = parse_cli_args()
    sampling_time_coeff = read_sampling_time_coeff(args.filepath)
    df = read_sampling_dataframe(args.filepath, sampling_time_coeff)
    show_sampling_stats(df, sampling_time_coeff)
    plot_rigol_waveform(df, args.n_bins, args.o)


if __name__ == "__main__":
    main()
