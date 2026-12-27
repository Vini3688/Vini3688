# Planejamento da produção em uma confeitaria

[Voltar ao perfil](../README.md) · Extensão II · Novembro e dezembro de 2026 · 3 encontros, 6 horas

A confeiteira precisava decidir quanto preparar antes de conhecer todos os pedidos do dia. Fazer a mesma quantidade todos os dias ignorava dois padrões dos três meses analisados. A demanda crescia no fim de semana e perdia força na segunda metade do mês.

## Da observação ao plano

1. Levantamos as vendas dos cinco produtos e identificamos os períodos de maior procura.
2. Estabelecemos quantidades de referência por produto. As duas primeiras semanas usam 5 unidades por dia útil e 8 por dia de fim de semana. Nas duas seguintes usamos 3 e 5, respectivamente.
3. Para reduzir variações entre fornadas, definimos critérios para a escolha dos ingredientes, o tamanho dos ovos e a medição com balança e medidores.
4. Para eventuais excedentes, propusemos oferecer combos a clientes recorrentes, respeitando as condições de consumo e conservação.

## Simulação de quatro semanas

Na pasta do projeto, execute com Python 3.9 ou superior, sem instalar bibliotecas.

```sh
python plano.py
python plano.py --produtos 3
```

| Semana | Segunda a sexta | Sábado e domingo | Total para cinco produtos |
| --- | ---: | ---: | ---: |
| 1 | 125 | 80 | 205 |
| 2 | 125 | 80 | 205 |
| 3 | 75 | 50 | 125 |
| 4 | 75 | 50 | 125 |

O total de **660 unidades** representa um cenário de 28 dias com produção diária. Ele não inclui feriados, dias adicionais do mês ou ajustes por encomendas. As quantidades são referências de planejamento, sem garantia de venda.

## Como avaliar o plano

A empreendedora relatou mais tranquilidade e tempo livre. Para testar o resultado quantitativo, eu registraria diariamente produção, vendas, descartes e pedidos recusados por falta de produto. Compararia dias equivalentes antes de reduzir um lote. Uma queda nas sobras pode esconder perda de vendas.

Fonte documental — Relatório final de Extensão II, seções “Durante a ação” e “Resultado da ação”.
