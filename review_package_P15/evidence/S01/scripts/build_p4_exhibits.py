"""Render Article 14 exhibits from frozen S01/REV2 rows. No model imports."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm

ARTICLE = Path(__file__).resolve().parents[1]
ROOT = ARTICLE.parent
MAIN = ROOT / "research_exports/v9_4_p_main_8000_s01"
REV = ROOT / "research_exports/v9_4_p_main_8000_s01_postrun_evidence_rev2"
FIG = ARTICLE / "figures"
TAB = ARTICLE / "tables"
AREA = "int_obs_G_other_deficit_pc"
TIME = "int_G_other_below_norm_indicator"
OWNER_AREA = "int_obs_G_owner_deficit_pc"
ARM_ORDER = ("OFF", "PRIOR_ONLY", "D", "C")
CONTRASTS = ("C-D", "D-PRIOR_ONLY", "C-PRIOR_ONLY", "PRIOR_ONLY-OFF", "D-OFF", "C-OFF")
CLASSES = ((-1, 0), (-1, 1), (0, 0), (1, 0), (1, 1))
BLUE, TEAL, ORANGE, GRAY = "#244766", "#087e83", "#a74921", "#6b7280"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 10,
    "axes.labelsize": 9, "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#657280", "text.color": "#182633",
    "axes.labelcolor": "#182633", "xtick.color": "#304454", "ytick.color": "#304454",
    "svg.fonttype": "path", "svg.hashsalt": "article14-p4-v1", "pdf.fonttype": 42,
})


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_csv(path, rows, fields=None):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def validate_inputs(paths):
    sources = read_json(ROOT / "article_14_audit/ARTICLE_14_SOURCE_MANIFEST.json")
    expected = {item["path"]: item["sha256"] for item in sources["files"]}
    for path in paths:
        relative = path.relative_to(ROOT).as_posix()
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected.get(relative):
            raise ValueError(f"Frozen input hash absent or different: {relative}")


def md_table(path, title, lead, labels, rows):
    lines = [f"# {title}", "", lead, "", "| " + " | ".join(labels) + " |",
             "| " + " | ".join("---" for _ in labels) + " |"]
    lines.extend("| " + " | ".join(map(str, row)) + " |" for row in rows)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def src_table(report, title):
    section = report.split("## " + title + "\n", 1)[1].split("\n## ", 1)[0]
    lines = [line for line in section.splitlines() if line.startswith("|")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines[2:]]


def save(fig, stem, preview):
    fig.savefig(FIG / f"{stem}.svg", metadata={"Date": None}, facecolor="white")
    fig.savefig(FIG / f"{stem}.pdf", metadata={"CreationDate": None, "ModDate": None}, facecolor="white")
    if preview:
        fig.savefig(preview / f"{stem}.png", dpi=135, facecolor="white")
    plt.close(fig)


def panel(ax, letter):
    ax.text(-0.11, 1.045, letter, transform=ax.transAxes, fontweight="bold", fontsize=11)


def matrix(ax, counts, xlabels, ylabels, xlabel, ylabel):
    # A fixed colour scale across all figures. Zero is neutral and explicitly printed.
    norm = PowerNorm(gamma=.48, vmin=0, vmax=4216)
    ax.imshow(counts, cmap="Blues", norm=norm)
    ax.set_xticks(range(len(xlabels)), xlabels)
    ax.set_yticks(range(len(ylabels)), ylabels)
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    for y, row in enumerate(counts):
        for x, value in enumerate(row):
            ax.text(x, y, f"{value:,}", ha="center", va="center",
                    color="white" if norm(value) > .67 else "#182633", fontweight="bold")


def signs(joint, second, stratum="ALL"):
    return {(int(row["area_sign"]), int(row["second_sign"])): int(row["n"])
            for row in joint if row["contrast"] == "C-D" and row["stratum"] == stratum
            and row["second"] == second}


def sign_grid(data):
    return [[data[(a, b)] for b in (-1, 0, 1)] for a in (-1, 0, 1)]


def figure_primary(worlds, joint, preview):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.5, 3.65),
                                     gridspec_kw={"width_ratios": [1.8, 1]}, layout="constrained")
    for cls, color in [((-1, 0), TEAL), ((-1, 1), BLUE), ((1, 0), ORANGE), ((1, 1), ORANGE)]:
        rows = [row for row in worlds if primary_class(row) == cls]
        left.scatter([float(row[AREA]) for row in rows], [float(row[TIME]) for row in rows],
                     s=8, c=color, linewidths=0, alpha=.28, zorder=3)
    left.axvline(0, color=GRAY, lw=.8, ls="--")
    left.axhline(0, color=GRAY, lw=.8, ls="--")
    left.scatter([0], [0], s=104, c="white", edgecolor=BLUE, linewidth=1.5, zorder=4)
    left.annotate("4,098 joint ties", (0, 0), xytext=(-.39, 1.23),
                  arrowprops={"arrowstyle": "-", "color": BLUE}, color=BLUE, ha="center")
    left.set(xlabel="C − D deficit area (G/person)", ylabel="C − D time below norm (years)",
             xlim=(-1.54, .33), ylim=(-.43, 6.8))
    panel(left, "A")
    matrix(right, sign_grid(signs(joint, TIME)), ("Less", "Tie", "More"), ("Less", "Tie", "More"),
           "Time below norm under C", "Deficit area under C")
    panel(right, "B")
    save(fig, "FIGURE_02_PRIMARY_JOINT", preview)


def figure_strata(quantiles, preview):
    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(8.5, 5.3), layout="constrained")
    for i, (ax, metric, label, bounds) in enumerate(zip(
            axes, (AREA, TIME), ("C − D deficit area (G/person)", "C − D time below norm (years)"),
            ((-1.55, .37), (-.58, 7.3)))):
        ax.axhspan(7.5, 15.5, color="#eaf3f5", zorder=0)
        ax.axvline(0, color=GRAY, lw=.8, ls="--")
        for s in range(16):
            row = quantiles[(str(s), metric)]
            lo, hi, mid, mean = (float(row[k]) for k in ("p05", "p95", "median", "mean"))
            ax.hlines(s, lo, hi, color=BLUE, lw=1.25)
            ax.plot([lo, hi], [s, s], "|", color=BLUE, ms=4)
            ax.plot(mid, s, marker="|", color="#182633", ms=10, mew=1.45)
            ax.plot(mean, s, "o", ms=5, mec=TEAL, mfc="white", label="Mean" if s == 0 else None)
        ax.set(xlabel=label, xlim=bounds, yticks=range(16), ylim=(15.65, -.7))
        panel(ax, "AB"[i])
    axes[0].set_ylabel("Registered stratum (500 worlds each)")
    axes[1].text(7.13, 13, "Upper G-goal\nstrata", ha="right", va="center", fontsize=8)
    axes[0].set_title("Deficit area")
    axes[1].set_title("Time below norm")
    fig.suptitle("Open circles: means  |  Ticks: medians  |  Lines: empirical p05–p95", fontsize=9)
    save(fig, "FIGURE_03_REGISTERED_STRATA", preview)


def figure_group_resources(joint, preview):
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 7.3), layout="constrained")
    for letter, ax, metric, label in zip("ABCD", axes.flat,
            (OWNER_AREA, "terminal_R", "terminal_K", "terminal_AUTO"),
            ("Owners’ deficit area", "Terminal fossil R", "Terminal operating REN", "Terminal AUTO")):
        matrix(ax, sign_grid(signs(joint, metric)), ("Less", "Tie", "More"), ("Less", "Tie", "More"),
               f"{label} under C", "Other residents’ deficit area under C")
        panel(ax, letter)
    save(fig, "FIGURE_04_GROUP_RESOURCE_JOINT", preview)


def figure_controls(absolute, result, preview):
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 5.7), layout="constrained")
    configs = [(1, "Total G delivered (G)", (0, 9.4)), (2, "Other residents’ deficit area (G/person)", (0, .96)),
               (3, "Other residents’ time below norm (years)", (0, 9.45)), (4, "Owners’ deficit area (G/person)", (0, .96))]
    for letter, ax, (col, label, bounds) in zip("ABCD", axes.flat, configs):
        vals = [result["arms"][arm]["mean_G"] if col == 1 else float(absolute[arm][col]) for arm in ARM_ORDER]
        ax.barh(range(4), vals, color=("#aab4bd", "#8194a5", BLUE, TEAL), height=.58)
        for y, value in enumerate(vals):
            ax.annotate(f"{value:.4f}", (value, y), xytext=(5, 0), textcoords="offset points", va="center")
        ax.set(yticks=range(4), yticklabels=("OFF", "PRIOR_ONLY", "O_D", "O_C"), xlim=bounds,
               ylim=(3.6, -.6), xlabel=label)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
        panel(ax, letter)
    save(fig, "FIGURE_05_FOUR_ARM_OUTCOMES", preview)


def figure_r16(pair, result, preview):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.5, 3.3),
                                      gridspec_kw={"width_ratios": [1.35, 1]}, layout="constrained")
    vals = [result["arms"][a]["R16"] for a in ARM_ORDER]
    left.barh(range(4), vals, color=("#aab4bd", "#8194a5", BLUE, TEAL), height=.58)
    for y, n in enumerate(vals):
        left.annotate(f"{n:,}", (n, y), xytext=(5, 0), textcoords="offset points", va="center")
    left.set(yticks=range(4), yticklabels=("OFF", "PRIOR_ONLY", "O_D", "O_C"),
             ylim=(3.6, -.6), xlim=(0, 8000), xlabel="R16 passes (of 8,000 worlds)")
    left.spines["left"].set_visible(False)
    left.tick_params(axis="y", length=0)
    panel(left, "A")
    matrix(right, [[pair[(d, c)] for c in ("False", "True")] for d in ("False", "True")],
           ("Fail", "Pass"), ("Fail", "Pass"), "O_C R16", "O_D R16")
    panel(right, "B")
    save(fig, "FIGURE_06_R16_PAIRED", preview)


def primary_class(row):
    return int(row[f"{AREA}_sign"]), int(row[f"{TIME}_sign"])


def figure_resource_by_class(worlds, joint, preview):
    fig, axes = plt.subplots(1, 3, figsize=(9.5, 4.3), layout="constrained", sharex=True)
    fields = ("terminal_R", "terminal_K", "int_actual_install_cut")
    labels = ("C − D terminal R (R stock)", "C − D operating REN (K_REN)",
              "C − D installation displacement (G)")
    counts = signs(joint, TIME)
    buckets = {cls: [] for cls in CLASSES}
    for row in worlds:
        buckets[primary_class(row)].append(row)
    for letter, ax, field, label in zip("ABC", axes, fields, labels):
        for i, cls in enumerate(CLASSES):
            rows = buckets[cls]
            # Horizontal displacement is only a deterministic visual de-overlap.
            x = [i + .29 * ((int(row["world_id"].split("_")[-1]) * 71 % 101) / 50 - 1) for row in rows]
            ax.scatter(x, [float(row[field]) for row in rows], s=4, alpha=.16,
                       color=(TEAL, BLUE, GRAY, ORANGE, ORANGE)[i], linewidths=0)
        ax.axhline(0, color="#566373", lw=.75, linestyle="--")
        ax.set(ylabel=label, xticks=range(5), xticklabels=("− / 0", "− / +", "0 / 0", "+ / 0", "+ / +"))
        ax.set_xlabel("Area sign / time sign")
        panel(ax, letter)
    fig.suptitle("Primary joint classes: " + "  |  ".join(f"{counts[c]:,}" for c in CLASSES) + " worlds",
                 fontsize=9)
    save(fig, "FIGURE_B1_PHYSICAL_BY_PRIMARY_CLASS", preview)


def fmt(value):
    formatted = f"{float(value):.4f}"
    if formatted == "-0.0000":
        formatted = "0.0000"
    return formatted.replace("-", "−").replace(".", ",")


def make_tables(joint, quantiles, strata, absolute, result, pair, dist, report, worlds):
    metric_labels = {
        "int_G_final": ("Выдача G", "G"), AREA: ("Площадь дефицита остальных", "G/чел."),
        TIME: ("Время ниже нормы у остальных", "годы"), OWNER_AREA: ("Площадь дефицита владельцев", "G/чел."),
        "int_obs_G_other_delivered": ("Поставка G остальным", "G"),
        "int_obs_G_owner_delivered": ("Поставка G владельцам", "G"),
        "int_obs_G_other_pc": ("Поставка G остальным", "G/чел."),
        "int_obs_G_owner_pc": ("Поставка G владельцам", "G/чел."),
        "int_G_owner_below_norm_indicator": ("Время ниже нормы у владельцев", "годы"),
        "int_actual_install_cut": ("Вытеснение осуществимого монтажа", "G"),
        "int_G_AUTO": ("Дебет G на AUTO", "G"), "int_G_REN": ("Дебет G на REN", "G"),
        "int_R_use": ("Накопленный расход R", "ед. R"),
        "int_P_draw": ("Накопленный расход Ph", "ед. Ph"),
        "terminal_AUTO": ("Конечный AUTO", "K_AUTO"), "terminal_K": ("Конечный действующий REN", "K_REN"),
        "terminal_R": ("Конечный R", "ед. R"), "terminal_Ph": ("Конечный Ph", "ед. Ph"),
        "int_start": ("Начатый REN", "K_REN"), "int_install": ("Монтаж частного AUTO", "K_AUTO"),
        "int_install_pub": ("Монтаж публичного AUTO", "K_AUTO"),
    }
    keyed = {(row["contrast"], row["metric"]): row for row in dist}
    metrics = list(metric_labels)
    md_table(TAB / "TABLE_02A_FOUR_ARM_ABSOLUTES.md", "Таблица 2A. Абсолютные результаты четырёх режимов",
             "Средние за T16 по 8 000 карточкам в каждом режиме. Числа округлены до четырёх знаков, конечные запасы отмечены отдельно. Источники — MAIN RESULT.json и REV2, раздел «Абсолютные результаты».",
             ["Режим", "G, всего", "Площадь остальных, G/чел.", "Время остальных, лет", "Площадь владельцев, G/чел.",
              "AUTO, K_AUTO", "REN, K_REN", "R, ед. R", "Ph, ед. Ph"],
             [(a, fmt(result["arms"][a]["mean_G"]), *(fmt(x) for x in absolute[a][2:9])) for a in ARM_ORDER])
    md_table(TAB / "TABLE_02B_SIX_PAIRED_CONTRASTS.md", "Таблица 2B. Средние шести парных контрастов",
             "В каждом контрасте 8 000 миров. Разности взяты из MAIN UNCONDITIONAL_DISTRIBUTIONS.csv. Округлённый ноль может соответствовать величине в пределах допуска. Точные значения и числа знаков даны в TABLE_B2.",
             ["Показатель", "Единица", *CONTRASTS],
             [(*metric_labels[m], *(fmt(keyed[(c, m)]["mean"]) for c in CONTRASTS)) for m in metrics])
    ro = []
    for row in src_table(report, "Все 16 страт"):
        s = row[0]
        match = next(x for x in strata if x["stratum"] == s)
        q = [quantiles[(s, k)] for k in (AREA, TIME)]
        ro.append((s, *[("ниж." if match[k] == "low" else "верх.") for k in ("geo", "Ph", "c_REN")],
                   match["worlds"], *[fmt(v[k]) for v in q for k in ("mean", "median", "p05", "p95")],
                   row[4], row[5], row[6]))
    md_table(TAB / "TABLE_B1_STRATIFIED_PRIMARY.md", "Таблица B1. Основные исходы по 16 стратам",
             "Площадь в G/чел., время в годах. Страты 0–7 имеют цель G ниже 0,5; страты 8–15 — верхнюю половину. Порядок R16: OFF / PRIOR_ONLY / D / C. Источники — REV2 STRATIFIED_QUANTILES.csv, STRATA_CROSSWALK.csv и научный отчёт.",
             ["Страта", "geo", "Ph", "c_REN", "n", "Площадь ср.", "медиана", "p05", "p95",
              "Время ср.", "медиана", "p05", "p95", "Класс −/+", "Связка 0/0", "R16 PASS"], ro)
    write_csv(TAB / "TABLE_B2_FROZEN_PAIRED_DISTRIBUTIONS.csv", dist)
    write_csv(TAB / "TABLE_B3_PRIMARY_JOINT_CELLS.csv",
              [x for x in joint if x["contrast"] == "C-D" and x["second"] == TIME])
    fields = ["world_id", "stratum", f"{AREA}_sign", f"{TIME}_sign", AREA, TIME,
              "int_actual_install_cut", "int_G_AUTO", "int_G_REN", "int_R_use", "terminal_R",
              "terminal_Ph", "terminal_AUTO", "terminal_K"]
    write_csv(TAB / "TABLE_B4_PHYSICAL_BY_PRIMARY_WORLD.csv",
              [{k: row[k] for k in fields} for row in worlds], fields)
    md_table(TAB / "TABLE_03_R16.md", "Таблица 3. Прохождение ретроспективного экрана R16",
             "В каждом режиме 8 000 миров. Разногласие хотя бы между двумя режимами — 52 мира. В прямой паре 27 расхождений. Значения в строках D–C даны в порядке D, затем C. Источники — MAIN RESULT.json, REV2 R16_PAIR_COUNTS.csv и R16_52_SUMMARY.csv.",
             ["Сопоставление", "Условие", "Число миров"],
             [(a, "PASS", result["arms"][a]["R16"]) for a in ARM_ORDER] +
             [("D–C", f"{d}/{c}", pair[(d, c)]) for d in ("False", "True") for c in ("False", "True")] +
             [("52 несогласованных мира", "Различается флаг AUTO: работа в последний год", 49),
              ("52 несогласованных мира", "Различается флаг AUTO: конечная мощность", 38),
              ("52 несогласованных мира", "Различается флаг AUTO: суммарный ремонт", 3)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview-dir", type=Path, help="Also write PNG previews to a separate directory")
    preview = parser.parse_args().preview_dir
    if preview:
        preview.mkdir(parents=True, exist_ok=True)
    data = REV / "data"
    exports = {
        MAIN / "R16_STRATIFIED_ATOMS.csv": "TABLE_B5_R16_STRATIFIED_ATOMS.csv",
        data / "R16_52_WORLDS.csv": "TABLE_B6_R16_DISCORDANT_WORLDS.csv",
        data / "NUMERIC_EIGHT_WORLD_DETAILS.csv": "TABLE_B7_ALL_537_SIGN_CHANGES.csv",
        data / "NUMERIC_SWITCH_ROOT_CAUSE_OR_MISSING_LOGS.csv": "TABLE_B8_NUMERICAL_SWITCH_LOGS.csv",
        data / "NUMERIC_EIGHT_WORLD_ABSOLUTES.csv": "TABLE_B9_NUMERICAL_ABSOLUTES.csv",
        data / "JOINT_MATRICES.csv": "TABLE_B10_JOINT_MATRICES.csv",
    }
    inputs = [
        MAIN / "RESULT.json", MAIN / "UNCONDITIONAL_DISTRIBUTIONS.csv", data / "STRATIFIED_QUANTILES.csv",
        data / "STRATA_CROSSWALK.csv", data / "JOINT_WORLD_CLASSIFICATIONS.csv",
        data / "R16_PAIR_COUNTS.csv", REV / "04_SCIENTIFIC_RESULTS_RU.md", *exports,
    ]
    validate_inputs(inputs)
    result = read_json(inputs[0])
    dist = read_csv(inputs[1])
    quant = {(x["stratum"], x["metric"]): x for x in read_csv(inputs[2]) if x["contrast"] == "C-D"}
    strata = read_csv(inputs[3])
    worlds = [x for x in read_csv(inputs[4]) if x["contrast"] == "C-D"]
    pair = {(x["D"], x["C"]): int(x["worlds"]) for x in read_csv(inputs[5])}
    report = inputs[6].read_text(encoding="utf-8-sig")
    absolute = {x[0]: x for x in src_table(report, "Абсолютные результаты")}
    joint = read_csv(data / "JOINT_MATRICES.csv")
    if len(worlds) != 8000 or len({x["world_id"] for x in worlds}) != 8000 or sum(pair.values()) != 8000:
        raise ValueError("Incomplete paired data")
    if set(map(primary_class, worlds)) != set(CLASSES):
        raise ValueError("Unexpected primary joint classes")
    if len(read_csv(data / "NUMERIC_EIGHT_WORLD_DETAILS.csv")) != 537:
        raise ValueError("Secondary sign changes are incomplete")
    figure_primary(worlds, joint, preview)
    figure_strata(quant, preview)
    figure_group_resources(joint, preview)
    figure_controls(absolute, result, preview)
    figure_r16(pair, result, preview)
    figure_resource_by_class(worlds, joint, preview)
    make_tables(joint, quant, strata, absolute, result, pair, dist, report, worlds)
    for source, name in exports.items():
        shutil.copyfile(source, TAB / name)
    print(f"Rendered 6 figure pairs and 13 tables with Matplotlib {matplotlib.__version__}.")


if __name__ == "__main__":
    main()
