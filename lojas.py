from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "Pedido": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Estado": ["PE", "SP", "RJ", "BA", "MG", "SP", "PE", "BA", "SP", "RJ"],
    "Peça": [
        "camiseta",
        "calça jeans",
        "Vestido",
        "Jaqueta",
        "Camiseta",
        "Tênis",
        "vestido",
        "calça jeans",
        "jaqueta",
        "camiseta",
    ],
    "valor_venda": [80.0, 180.0, 150.0, 250.0, 80.0, 220.0, 150.0, 180.0, 250.0, 80.0],
}

df = pd.DataFrame(dados)
vendas_por_estado = (
    df.groupby("Estado")["valor_venda"].sum().sort_values(ascending=False)
)

print("Faturamento total por estado (R$):")
print(vendas_por_estado.to_string(float_format=lambda valor: f"{valor:.2f}"))
print("\nGráfico de faturamento por estado:")
maior_faturamento = vendas_por_estado.max()
for estado, faturamento in vendas_por_estado.items():
    tamanho_barra = round(faturamento / maior_faturamento * 40) if maior_faturamento else 0
    barra = "#" * tamanho_barra
    print(f"{estado:>2} | {barra} R$ {faturamento:.2f}")

fig, ax = plt.subplots(figsize=(8, 5))
vendas_por_estado.plot(kind="bar", color="#2E86C1", edgecolor="black", ax=ax)
ax.set_title("Total de vendas por estado - Loja de Roupas", fontsize=13)
ax.set_xlabel("Estado", fontsize=11)
ax.set_ylabel("Faturamento (R$)", fontsize=11)
ax.tick_params(axis="x", labelrotation=0)
ax.grid(axis="y", linestyle="--", alpha=0.6)
fig.tight_layout()

caminho_grafico = Path(__file__).resolve().with_name("vendas_por_estado.png")
fig.savefig(caminho_grafico, dpi=150, bbox_inches="tight")
print(f"\nGráfico salvo em: {caminho_grafico}")
plt.show()

