# Gestão de prazos em serviços contábeis

[Voltar ao perfil](../README.md) · Extensão I · 23 de novembro a 2 de dezembro de 2026 · 5 encontros, 10 horas

Uma profissional autônoma precisava acompanhar novos clientes, obrigações, documentos e cobranças. Uma entrega podia depender de um documento ainda em poder do cliente. Por isso, além da data final, era importante saber qual ação tomar.

## Como aplicamos o PDCA

| Etapa | Trabalho realizado |
| --- | --- |
| Planejar | Entrevistamos a profissional e mapeamos o fluxo de atendimento e as principais dificuldades. |
| Executar | Construímos em conjunto uma planilha de clientes e demandas, com cálculo dos dias restantes e contagem de pendências semanais. |
| Verificar | Em uma oficina com casos fictícios, conferimos os cálculos e a sequência de atendimento. |
| Agir | Definimos uma rotina de atualização e revisão semanal para que a profissional mantivesse o controle de forma autônoma. |

A parceira passou a organizar o calendário e atualizar os próprios controles. O relatório registra essa autonomia, sem quantificar atrasos evitados.

## Demonstração reproduzível

Esta versão em Python 3.9+ ilustra uma regra de priorização criada para o portfólio. Execute nesta pasta.

```sh
python fila.py --data 2026-12-02
```

O [arquivo de exemplo](exemplo.csv) contém cinco tarefas fictícias. A rotina ignora a concluída e ordena quatro demandas pelo vencimento.

| Cliente | Dias até vencer | Próxima ação |
| --- | ---: | --- |
| B | −1 | Confirmar recebimento |
| C | 0 | Revisar cadastro |
| A | 1 | Conferir documentos |
| E | 7 | Agendar retorno |

O resumo indica uma tarefa vencida e duas com vencimento entre 2 e 8 de dezembro, inclusive. A de 9 de dezembro entra na janela no dia seguinte. Sem o argumento de data, o programa usa a data local.

O exemplo trabalha com dias corridos e datas já informadas. Uma revisão humana continua necessária para identificar dependências e urgências.

Fonte documental — Relatório final de Extensão I, seções “Durante a ação” e “Resultado da ação”.
