# Análise de Code Smells — ReportGenerator.js

**Arquivo:** `src/ReportGenerator.js`
**Método analisado:** `generateReport` (linhas 11-68)
**Ferramenta:** ESLint 8 + eslint-plugin-sonarjs 0.21

---

## Smell 1: Long Method

| Item | Detalhe |
|---|---|
| Onde | `generateReport`, linhas 11-68 |
| Tamanho | ~60 linhas |
| Problema | Concentra cabeçalho, corpo, rodapé, filtragem e formatação |
| Solução | Extract Method |

O método executa múltiplas responsabilidades em sequência. Não é possível
reaproveitar a lógica de cabeçalho sem copiar o método inteiro.

---

## Smell 2: Cognitive Complexity

| Item | Detalhe |
|---|---|
| Onde | Aninhamento dentro do `for` (linhas 27-55) |
| Valor SonarJS | 27 |
| Threshold configurado | 10 |
| Solução | Decompose Conditional + Extract Method |

Estrutura de aninhamento:

```
for → if role → if format → if priority → if format
```

Além da complexidade, o SonarJS reporta `no-collapsible-if` na linha 43,
indicando que dois `if` aninhados podem ser combinados.

---

## Smell 3: Duplicated Code

| Item | Detalhe |
|---|---|
| Onde | Blocos CSV/HTML repetidos 4 vezes |
| Linhas | 16-24, 35-42, 46-52, 58-65 |
| Solução | Replace Conditional with Polymorphism |

A mesma estrutura condicional aparece no cabeçalho, corpo (ADMIN), corpo (USER)
e rodapé. A string de formatação CSV `${item.id},${item.name},${item.value},${user.name}`
se repete nas linhas 36 e 47.

---

## Smell 4: Magic Numbers

| Item | Detalhe |
|---|---|
| Onde | Linhas 30 e 45 |
| Valores | `1000` e `500` |
| Solução | Introduce Explaining Constant |

Sem nomes descritivos, não é possível entender o significado dos valores
sem ler comentários ou contexto externo.

---

## Smell 5: Divergent Change

| Item | Detalhe |
|---|---|
| Onde | Todo o método `generateReport` |
| Problema | Muda por motivo de negócio E motivo de formatação |
| Solução | Extract Class (Strategy Pattern) |

Violação do Single Responsibility Principle. Lógica de filtragem e lógica
de apresentação estão no mesmo método.

---

## Resultado do ESLint

```
$ npx eslint src/

src/ReportGenerator.js
  11:3   error  Refactor this function to reduce its Cognitive Complexity
                  from 27 to the 10 allowed  sonarjs/cognitive-complexity
  43:14  error  Merge this if statement with the nested one
                  sonarjs/no-collapsible-if

2 problems (2 errors, 0 warnings)
```
