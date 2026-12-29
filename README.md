# Validador de apontamentos de produção

Validador em Python que confere apontamentos de produção de um arquivo CSV.

## O problema
Lidar com apontamento de produção é estar sujeito ao erro cotidiano, seja por conta da correria de um turno intenso ou por desatenção do apontador.
Basta um dígito trocado, uma data errada, um lançamento feito na correria do turno para o problema aparecer.

O indicador não fecha, alguém precisa voltar atrás para descobrir o que aconteceu e, enquanto isso, o planejamento e a gestão trabalham com um número em que não dá para confiar. Se ninguém perceber o erro, a decisão é tomada em cima dele.

Criei este validador simples para reduzir isso e possibilitar que a conferência aconteça no começo do caminho, quando o erro ainda é fácil de corrigir.

## Regras
| Situação | Resultado |
|---|---|
| Data futura | rejeitado |
| Produção negativa | rejeitado |
| Meta zero com produção | alerta |
| Desvio de 25% ou mais da meta | alerta |
| Demais casos | aceito |

Quando há mais de um motivo de rejeição, todos são mostrados. Assim o apontador corrige tudo de uma vez.

## Caso de uso
1. O usuário preenche o `apontamentos.csv`;
2. Executa o validador;
3. Vê o status e o motivo de cada máquina, além dos totais;
4. Corrige os dados e executa novamente;

## Como rodar (Windows)
```
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe validador.py
.\.venv\Scripts\python.exe -m pytest -v
```

## Testes
9 testes com pytest, incluindo valores de fronteira.

## Próximos passos (v2)
- Banco de dados no lugar do CSV;
- Log de alterações: quem mudou, o quê e quando;
- Autorização e justificativa para correções;
- Tratamento de linhas vazias ou com formato inválido;

Os dados deste repositório são fictícios.