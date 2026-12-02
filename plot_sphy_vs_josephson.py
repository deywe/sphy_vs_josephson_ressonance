import pandas as pd
import matplotlib.pyplot as plt

# 1. Leitura direta do dataset gerado pelo programa C99
df = pd.read_csv("sphy_vs_josephson_dataset.csv")

# 2. Configuracao do grafico comparativo (2 paineis)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
fig.patch.set_facecolor("#0f172a")

for ax in (ax1, ax2):
    ax.set_facecolor("#1e293b")
    ax.tick_params(colors="#e2e8f0")
    ax.grid(True, linestyle="--", alpha=0.25, color="#94a3b8")
    for spine in ax.spines.values():
        spine.set_color("#475569")

# Painel 1: Coerencia de Fase (%) vs Temperatura (escala log)
ax1.plot(df["temp_kelvin"], df["sphy_coherence_pct"], color="#10b981", linewidth=2.5, label="SPHY Toro T^2 (Deterministico)")
ax1.plot(df["temp_kelvin"], df["jos_coherence_pct"], color="#f43f5e", linewidth=2.5, label="Juncao Josephson (Transmon)")
ax1.set_xscale("log")
ax1.set_ylabel("Coerencia de Fase (%)", color="#e2e8f0", fontsize=11)
ax1.set_title("SPHY Toro T^2 vs. Juncao Josephson — Varredura Termica (15 mK -> 300 K)", color="#f8fafc", fontsize=13, fontweight="bold")
ax1.legend(facecolor="#0f172a", edgecolor="#475569", labelcolor="#f8fafc")

# Painel 2: Vazamento de Estado |2> (%) e Deriva de Fase Josephson
ax2.plot(df["temp_kelvin"], df["jos_leakage_pct"], color="#f59e0b", linewidth=2.2, label="Vazamento Nivel |2> Josephson (%)")
ax2.plot(df["temp_kelvin"], df["sphy_max_potential"] * 100.0, color="#06b6d4", linewidth=2.0, linestyle="--", label="Potencial Geodesico SPHY (%)")
ax2.set_xscale("log")
ax2.set_xlabel("Temperatura Fisica (Kelvin - Escala Logaritmica)", color="#e2e8f0", fontsize=11)
ax2.set_ylabel("Vazamento / Potencial (%)", color="#e2e8f0", fontsize=11)
ax2.legend(facecolor="#0f172a", edgecolor="#475569", labelcolor="#f8fafc")

plt.tight_layout()
plt.savefig("sphy_vs_josephson_chart.png", dpi=150)
print("Grafico salvo em: sphy_vs_josephson_chart.png")
plt.show()
