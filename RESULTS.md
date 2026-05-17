# Resultados da Validação

## ESLint — código refatorado

```
$ npx eslint src/ReportGenerator.refactored.js
(sem erros)
```

## ESLint — código original

```
$ npx eslint src/ReportGenerator.js

src/ReportGenerator.js
  11:3   error  Cognitive Complexity from 27 to the 10 allowed
  43:14  error  Merge this if statement with the nested one

2 problems (2 errors, 0 warnings)
```

## Testes

```
$ npm test

PASS tests/ReportGenerator.refactored.test.js
  ReportGenerator (Rede de Segurança)
    ✓ deve lidar com array de itens vazio corretamente
    Admin User
      ✓ deve gerar um relatório CSV completo para Admin
      ✓ deve gerar um relatório HTML completo para Admin (com prioridade)
    Standard User
      ✓ deve gerar um relatório CSV filtrado para User
      ✓ deve gerar um relatório HTML filtrado para User

Test Suites: 1 passed, 1 total
Tests:       5 passed, 5 total
```

## Comparativo

| Métrica | Original | Refatorado |
|---|---|---|
| Erros ESLint | 2 | 0 |
| Complexidade cognitiva | 27 | abaixo de 10 |
| Números mágicos | 2 | 0 |
| Testes aprovados | 4 de 5 | 5 de 5 |
| Formatação | Condicionais acoplados | Strategy (CSVReportFormatter, HTMLReportFormatter) |

## Observação

O teste original falha porque o código produz `<tr ><td>` (espaço antes do `>`)
quando o item não tem prioridade. O refatorado gera `<tr${bold}><td>` sem espaço
extra, corrigindo o bug.
