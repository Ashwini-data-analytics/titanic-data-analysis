import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def save_plot(name):
    os.makedirs("outputs", exist_ok=True)
    plt.tight_layout()
    plt.savefig(
        f"outputs/{name}.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()


def create_visualization(df):

    # Professional common theme
    sns.set_theme(
        style="whitegrid",
        context="notebook"
    )

    # --------------------------------------------------
    # 1. Passenger Survival Count
    # --------------------------------------------------
    plt.figure(figsize=(7, 5))

    ax = sns.countplot(
        data=df,
        x="survived",
        hue="survived",
        palette='Set1'

    )

    ax.set_title(
        "Passenger Survival Count",
        fontsize=16,
        fontweight="bold",
        pad=15
    )
    ax.set_xlabel("Survival Status", fontsize=12)
    ax.set_ylabel("Number of Passengers", fontsize=12)


    ax.set_xticks(range(2))
    ax.set_xticklabels(["Did not survive","Survived"])

    for container in ax.containers:
        ax.bar_label(
            container,
            fontsize=10,
            fontweight="bold"
        )

    sns.despine()
    save_plot("survival_count")


    # --------------------------------------------------
    # 2. Survival Rate by Sex
    # --------------------------------------------------
    plt.figure(figsize=(7, 5))

    ax = sns.barplot(
        data=df,
        x="sex",
        y="survived",
        errorbar=None,
        hue='sex',
        palette='Set2',legend=True,

    )

    ax.set_title(
        "Survival Rate by Sex",
        fontsize=16,
        fontweight="bold",
        pad=15
    )

    ax.set_xlabel("Sex", fontsize=12)
    ax.set_ylabel("Survival Rate (%)", fontsize=12)

    ax.set_ylim(0, 1)

    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(
        ["0%", "20%", "40%", "60%", "80%", "100%"]
    )

    for container in ax.containers:
        labels = [
            f"{bar.get_height() * 100:.1f}%"
            for bar in container
        ]

        ax.bar_label(
            container,
            labels=labels,
            padding=3,
            fontsize=10,
            fontweight="bold"
        )

    sns.despine()
    save_plot("survival_by_sex")


    # --------------------------------------------------
    # 3. Survival by Passenger Class and Sex
    # --------------------------------------------------
    plt.figure(figsize=(8, 5))

    ax = sns.barplot(
        data=df,
        x="pclass",
        y="survived",
        hue="sex",
        errorbar=None,
        palette='Set2'
    )

    ax.set_title(
        "Survival by Passenger Class and Sex",
        fontsize=16,
        fontweight="bold",
        pad=15
    )
    ax.set_xlabel("Passenger Class", fontsize=12)
    ax.set_ylabel("Survival Rate (%)", fontsize=12)

    ax.set_ylim(0, 1)

    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(
        ["0%", "20%", "40%", "60%", "80%", "100%"]
    )

    ax.legend(
        title="Sex",
        loc="upper right"
    )

    sns.despine()
    save_plot("survival_by_class")


    # --------------------------------------------------
    # 4. Age Distribution by Survival
    # --------------------------------------------------
    plt.figure(figsize=(9, 5))

    ax = sns.histplot(
        data=df,
        x="age",
        hue="survived",
        bins=25,
        multiple="stack",
        kde=True,
        palette=['#F28E2B', '#4C78A8']

    )

    ax.set_title(
        "Age Distribution by Survival",
        fontsize=16,
        fontweight="bold",
        pad=15
    )
    ax.set_xlabel("Age", fontsize=12)
    ax.set_ylabel("Number of Passengers", fontsize=12)

    sns.despine()
    save_plot("age_distribution")


    # --------------------------------------------------
    # 5. Fare by Class and Survival
    # --------------------------------------------------
    plt.figure(figsize=(8, 5))

    ax = sns.boxplot(
        data=df,
        x="pclass",
        y="fare",
        hue="survived",

    )

    ax.set_title(
        "Fare by Passenger Class and Survival",
        fontsize=16,
        fontweight="bold",
        pad=15
    )
    ax.set_xlabel("Passenger Class", fontsize=12)
    ax.set_ylabel("Fare", fontsize=12)

    ax.legend(
        title="Survived",
        labels=["Did Not Survive", "Survived"]
    )

    sns.despine()
    save_plot("fare_by_class")


    # --------------------------------------------------
    # 6. Family Size and Survival
    # --------------------------------------------------
    plt.figure(figsize=(9, 5))

    ax = sns.pointplot(
        data=df,
        x="family_size",
        y="survived",
        errorbar=None,
        color='#2A9D8F'
    )

    ax.set_title(
        "Family Size and Survival",
        fontsize=16,
        fontweight="bold",
        pad=15
    )
    ax.set_xlabel("Family Size", fontsize=12)
    ax.set_ylabel("Survival Rate (%)", fontsize=12)

    ax.set_ylim(0, 1)

    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(
        ["0%", "20%", "40%", "60%", "80%", "100%"]
    )

    sns.despine()
    save_plot("family_size_survival")



    # --------------------------------------------------
    # 8. Correlation Heatmap
    # --------------------------------------------------
    plt.figure(figsize=(10, 7))

    numeric = df[
        [
            "survived",
            "pclass",
            "age",
            "sibsp",
            "parch",
            "fare",
            "family_size",
            "is_alone"
        ]
    ]

    correlation = numeric.corr()

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        center=0,
        linewidths=0.5,
        square=True
    )

    plt.title(
        "Correlation Heatmap",
        fontsize=16,
        fontweight="bold",
        pad=15
    )

    save_plot("correlation_heatmap")