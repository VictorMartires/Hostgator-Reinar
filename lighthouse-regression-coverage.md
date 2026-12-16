# Cobertura do guardrail Lighthouse

O checker `tools/check_lighthouse_regression.py` está coberto por 9 testes automatizados. A execução atual passou integralmente e atingiu 100% de cobertura de linhas.

## Resultado da execução

```text
Ran 9 tests in 0.213s

OK
```

## Cobertura medida

```text
Name                                   Stmts   Miss  Cover   Missing
--------------------------------------------------------------------
tools/check_lighthouse_regression.py      75      0   100%
--------------------------------------------------------------------
TOTAL                                     75      0   100%
```

Não há linhas descobertas no checker.

## Cenários validados

| Teste | Cenário | Resultado |
|---|---|---|
| `test_unchanged_metrics_pass` | CLS e LCP sem alteração | Passou |
| `test_small_regression_within_guardrail_passes_with_warning` | Piora pequena dentro dos limites | Passou com aviso |
| `test_cls_regression_beyond_allowed_delta_fails` | Regressão de CLS acima da margem permitida | Bloqueou corretamente |
| `test_cls_absolute_limit_crossing_fails` | CLS cruzando o limite absoluto de `0,10` | Bloqueou corretamente |
| `test_lcp_absolute_limit_crossing_fails` | LCP cruzando o limite absoluto de `2500 ms` | Bloqueou corretamente |
| `test_lcp_regression_beyond_relative_and_absolute_delta_fails` | Regressão de LCP acima das margens | Bloqueou corretamente |
| `test_preexisting_absolute_violations_are_warnings_when_stable` | Métrica já acima do limite, sem piora | Gerou aviso |
| `test_worsening_preexisting_lcp_still_fails` | Piora de LCP já acima do limite | Bloqueou corretamente |
| `test_script_entrypoint_runs_via_subprocess` | Execução real do script pelo entrypoint `__main__` | Passou |

## Comando de validação

A suíte pode ser executada localmente com:

```bash
python3 -m unittest discover \
  --start-directory tests \
  --pattern 'test_*.py' \
  --verbose
```

Para reproduzir a medição completa, incluindo o teste executado em subprocesso:

```bash
coverage erase
COVERAGE_PROCESS_START=.coveragerc coverage run --parallel-mode \
  -m unittest discover \
  --start-directory tests \
  --pattern 'test_*.py' \
  --verbose
coverage combine
coverage report \
  --include='tools/check_lighthouse_regression.py' \
  --fail-under=95 \
  -m
coverage xml \
  --include='tools/check_lighthouse_regression.py' \
  -o coverage.xml
```

## Execução no GitHub Actions

O workflow `.github/workflows/python-tests.yml` instala o `coverage.py`, executa a suíte, combina os dados dos processos principal e filho e aplica o limite mínimo de 95%.

O pipeline publica os seguintes artefatos:

- `coverage-report.txt`
- `coverage.xml`

O arquivo `.coveragerc` habilita a instrumentação dos subprocessos. Isso permite contabilizar o teste que executa diretamente `check_lighthouse_regression.py`.

## Arquivos relacionados

- `tools/check_lighthouse_regression.py`
- `tests/test_check_lighthouse_regression.py`
- `.coveragerc`
- `.github/workflows/python-tests.yml`
