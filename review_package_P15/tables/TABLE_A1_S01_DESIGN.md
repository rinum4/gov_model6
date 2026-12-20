# Таблица A1. Дизайн и параметры S01

| Ось | Диапазон и единица | Граница половин |
|---|---|---:|
| `G_final_goal` | 0.3–0.65 G/year | 0.5 |
| `geo` | 3–9 gross E/year | 6 |
| `Ph` | 0.4–22 Ph stock | 11.2 |
| `c_REN` | 1.35–2.7 G/K_REN | 2.025 |

Начальное состояние (K_base,R,Ph,A,A_pub,H,Q,B,K,D,P,B₂) = (0,55; 115; Ph₀; 2; 1; 0; 0; 0; 0; 0; 1; 0). У четырёх осей ниже приведены значения шаблона. На траектории их заменяют значения материализованной карточки. Коэффициенты ветви идеального внешнего притока сохранены в записи шаблона и не действуют в TRANSITION.

| Параметр кода | Значение шаблона | Единица |
|---|---:|---|
| `A_G_prod` | 1.35 | G/(K_AUTO·год) |
| `G_final_goal` | 0.3 | G/год |
| `G_rate_cap` | 4 | G/год |
| `K_base_prod` | 0.45 | G/(K_base·год) |
| `auto_eop` | 0.15 | E/(K_AUTO·год) |
| `auto_install_e` | 0.6 | E/K_AUTO |
| `auto_life` | 9 | год |
| `auto_repair_e` | 0.4 | E/K_AUTO |
| `auto_repair_g` | 0.55 | G/K_AUTO |
| `auto_repair_rate` | 0.05 | 1/год |
| `auto_wear` | 0.1 | 1/год |
| `build_limit` | 1.3 | K_REN/год |
| `c_A` | 1.1 | G/K_AUTO |
| `c_REN` | 1.35 | G/K_REN |
| `dism_e` | 0.4 | E/K_REN |
| `dism_limit` | 1.2 | K_REN/год |
| `e_G` | 0.4 | E/G |
| `ell` | 1 | площадь/K_REN |
| `eta` | 3 | 1 |
| `food_e` | 0.5 | E/F |
| `food_goal` | 1 | F/год |
| `food_ph` | 0.7 | Ph/F |
| `food_y` | 1.2 | F/(площадь·год) |
| `geo` | 9 | E/год |
| `grid` | 4 | E/год |
| `home` | 0.6 | E/год |
| `ideal_amp` | 2 | E/год |
| `ideal_tau` | 3 | год |
| `invest_E` | 1.4 | E/год |
| `invest_G` | 1.55 | G/год |
| `kR` | 1 | R/E валовой |
| `land` | 10 | площадь |
| `land_food` | 2 | площадь |
| `land_other` | 2 | площадь |
| `land_ren` | 5 | площадь |
| `ph_rate` | 1.5 | Ph/год |
| `public_share` | 0.333333333333333 | 1 |
| `q` | 1 | 1 |
| `ren_avail` | 0.8 | 1 |
| `ren_eop` | 0.15 | E/(K_REN·год) |
| `ren_g` | 1.5 | E/(K_REN·год) |
| `ren_install_e` | 0.9 | E/K_REN |
| `ren_life` | 8 | год |
| `ren_repair_e` | 0.4 | E/K_REN |
| `ren_repair_g` | 0.6 | G/K_REN |
| `ren_repair_rate` | 0.08 | 1/год |
| `ren_wear` | 0.12 | 1/год |
| `sG` | 0.75 | 1 |
| `sS` | 0.25 | 1 |
| `service_e` | 0.5 | E/S |
| `service_prod` | 1 | S/(K_AUTO·год) |
| `services` | 0.5 | S/год |
| `soil` | 1 | 1 |
| `tau_build` | 2.5 | год |
| `waste` | 0.1 | 1 |

Источник — MAIN WORLD_DOMAIN.json, MAIN_WORLDS.json и src/frozen_physical.py. Горизонт 16 лет, шаг 1/32 года. Уточнение 1/64 применяется к первым 16 карточкам каждой страты. Формат таблицы параметров сопоставим с таблицами приложения SDR REV5.19, значения принадлежат только S01.
