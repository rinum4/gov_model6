# P12L. Двухлетний ввод REN и замещение

Предрегистрация закреплена до запуска. Использована одна новая карточка P12L_NEW01 и четыре сочетания двух физических ограничений на единственной сетке 1/32. Исполнены восемь задач конечного класса, каждая с двумя фиксированными контрольными траекториями. Поиск и отдельная проверка каждого исполненного ребра через E4B/E2 завершились. Положительные пути исключили необходимость полного перебора. [Предрегистрация](../protocols/ARTICLE_14_P12L_PROTOCOL.md) · [Манифест](../protocols/ARTICLE_14_P12L_MANIFEST.json) · [Результаты](ARTICLE_14_P12L_RESULTS.csv)

## Достижимость, ввод и замещение

| Монтажная энергия, E/K_REN | Постоянная строительства, лет | Ввод отмеченной когорты, native / приоритет REN, K_REN | Полный ввод, native / приоритет REN, K_REN | Δ REN / Δ ископаемой энергии за последний квартал, E |
|---:|---:|---:|---:|---:|
| 0,9 | 1,25 | 0,039382 / 0,039681 | 0,517398 / 0,872306 | +0,078194 / −0,255340 |
| 0,9 | 2,5 | 0,026849 / 0,027173 | 0,348002 / 0,567815 | +0,048028 / −0,227443 |
| 1,8 | 1,25 | 0,039382 / 0,039681 | 0,517398 / 0,872306 | +0,078194 / −0,175268 |
| 1,8 | 2,5 | 0,026849 / 0,027173 | 0,348002 / 0,567815 | +0,048028 / −0,147372 |

Все восемь классов имеют положительный сертификат совместной цели. Нативный путь, доступный обоим классам, набрал 0,05 K_REN в первом квартале и ввёл ≥0,025 K_REN из отмеченной когорты во всех углах. Фиксированный приоритет REN тоже прошёл оба условия. Фиксированный приоритет AUTO не набрал отмеченный импульс ни в одном углу и ввёл ноль из этой когорты. При этом общий ввод REN на тех же AUTO-траекториях оставался положительным: 0,128188–0,162489 K_REN. Все 16 проверенных фиксированных траекторий выполнили Φ и полную норму каждой из восьми поставок на каждом узле терминального окна. Это насыщение на проверенных путях, без полной характеристики множества траекторий.

При сравнении фиксированного приоритета REN с native критерий замещения выдержан в 4/4 углах, при сравнении AUTO с native — в 0/4. Все восемь квартальных объёмов поставок сохранились точно в парных контрастах REN. Ископаемый запас в конце при приоритете REN выше соответствующего native, а фактический расход, использование REN и конечные запасы сохранены раздельно. Контраст относится к двум целостным траекториям. Расчёт когорты не доказывает, что весь спад использования ископаемой энергии вызван именно отмеченными 0,05 K_REN. Независимое восстановление баланса метки рациональной арифметикой совпало для всех 16 фиксированных путей. [Контроль атрибуции](../P12L/COHORT_RECONSTRUCTION.json) · [Каталог доказательств](../P12L/EVIDENCE_INDEX.json)

**H3/H4 — локальные нули по статусу совместной цели.** Между классами нет сертифицированного различия статуса и нет изменения этого контраста вдоль двух осей в проверенном блоке. При этом величины ввода и энергетического замещения различаются. Вывод ограничен одной карточкой, двумя каталогами и двумя годами. Он оставляет открытыми границы полного физического множества, распределительную эффективность и долгосрочную устойчивость.

```makefile
P12L_STATUS = COMPLETED
PRE_EXECUTION_FREEZE_STATUS = MANIFEST_PINNED_BEFORE_EXECUTION
N8_SUPPORT_STATUS = ISOLATED_H32_VERIFIED
COMMISSIONING_ATTRIBUTION_STATUS = VERIFIED_PRO_RATA_AND_INDEPENDENT_RATIONAL_CHECK
FACTORIAL_CELLS_COMPLETED = 4_PHYSICAL_CELLS; 8_CLASS_CERTIFICATES

REACHABLE_COUNT = 8
UNREACHABLE_COUNT = 0
UNKNOWN_COUNT = 0

H3_LONG_HORIZON_VERDICT = LOCAL_NULL_FOR_REGISTERED_JOINT_TARGET
H4_LONG_HORIZON_VERDICT = LOCAL_NULL_FOR_BINARY_CLASS_CONTRAST
COMMISSIONING_RESULT = NATIVE_AND_REN_PRIORITY_MEET_TAGGED_TARGET_IN_ALL_CELLS; AUTO_PRIORITY_DOES_NOT
SUBSTITUTION_RESULT = REN_PRIORITY_VS_NATIVE_4_OF_4; AUTO_PRIORITY_VS_NATIVE_0_OF_4
FUNCTIONAL_SATURATION_STATUS = FULL_NORMS_AT_EVERY_TERMINAL_WINDOW_NODE_ON_ALL_16_FIXED_PATHS
KEY_CERTIFIED_FINDINGS = SHARED_NATIVE_WITNESS; DIFFERENT_FIXED_POLICY_COMMISSIONING_AND_ENERGY_BALANCES
INTERPRETATION_LIMITS = ONE_CARD; EXACT_CATALOGUES; NO_COHORT_CAUSAL_ENERGY_ATTRIBUTION

PHYSICAL_STEPS = 2048_SEARCH_AND_VERIFICATION_PLUS_96_PREPARATION
E2_CALLS = 2048
RUNTIME = 263.541_S_EXECUTION
CERTIFICATE_VOLUME = 108960249_BYTES_COMPRESSED
BUDGET_STATUS = WITHIN_PREDECLARED_CAPS

P12_UNCHANGED = YES
P11C_UNCHANGED = YES
BASELINE_UNCHANGED = YES
S01_UNCHANGED = YES
MANUSCRIPT_UNCHANGED = YES
P13_READINESS = READY_FOR_BOUNDED_SYNTHESIS
```

SHA‑256 манифеста P12L: `474bbfd8141b8ee7eba8c06cb2924c14c4716918e25212fc6c50ebd2025d2f96`. S05B, S06, дополнительные карточки и h=1/64 не запускались. P13 не начат. [Машинные результаты](../P12L/EXECUTION_RESULTS.json)
