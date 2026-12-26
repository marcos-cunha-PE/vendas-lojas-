import pandas as pandas
import matplotlib as plt

#Dados fictícios de vendas 
dados={
    'Pedido':[101,102,103,104,105,106,107,108,109,110],
    'Estado':['PE','SP','RJ','BA','MG','SP','PE','BA','SP','RJ'],
    'Peça':['camiseta','calça jeans','Vestido','Jaqueta','Camiseta','Tênis','vestido','calça jeans','jaqueta','camiseta'],
    'valor_venda':[80.0,180.0,150.0,250.0,80.0,220.0,150.0,180.0,250.0,80.0,]
}
#Soma do faturamento por estado
df= pd.DataFrame(Dados)
vendas_por_estado = df.groupby('Estado')['valor_venda'].sum().sort_values(ascending=False)

#Exibir resumo no terminal
print.figure(figsize=(8,5))
vendas_por_estado.plot(kind='bar',color='#2E86C1',edgecolor='black')

plt.title('Total de vendas por estado-Loja de Roupas',fontsize=13)
plt.xlabel('Estado',fontsize=11)
plt.xticks('Faturamento(R$)',fontsize=11)
plt.xticks(rotation=0)
plt.grid(axis='y',linestyle='--',alpha=0.6)

plt.tight_layout()
plt.show()

