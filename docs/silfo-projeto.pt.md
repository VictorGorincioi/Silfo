# Silfo — projeto de engenharia (rev. B)

[English](silfo-design.md) · **Português**

Este documento dimensiona a asa voadora iónica Silfo com contas passo a passo. Todos os números saem do modelo [`silfo/calc/silfo_design.py`](../silfo/calc/silfo_design.py) (Python 3 sem bibliotecas extra); a saída completa está em [`silfo/calc/output.md`](../silfo/calc/output.md). Muda uma hipótese no bloco `ASSUMPTIONS`, corre outra vez e o projeto inteiro atualiza.

> **Estado:** estudo de conceito. Nada disto foi construído nem testado em voo. As hipóteses mais incertas estão marcadas com ⚠️.

---

## 0. Resumo: o que as contas mudaram

A rev. A (a página 3D original) era uma estimativa rápida. Quando se fazem as contas a sério, aparecem três problemas e a rev. B corrige-os.

| | Rev. A (estimativa) | Rev. B (calculada) | Porquê |
|---|---|---|---|
| Propulsor | ranhura fina ao longo do bordo de fuga | **duto dorsal central 0,85 × 0,13 m** | a ranhura só tinha 0,020 m² úteis dentro da espessura da asa; são precisos ~0,11 m² |
| Massa | 3,0 kg | **4,0 kg** | o fecho de massa mostra que mais bateria compensa até ~4–5 kg |
| Cruzeiro | 7 m/s | **8,1 m/s** | manter CL = 0,55 e margem de 1,35× sobre a perda com mais peso |
| Impulso de cruzeiro | 1,9 N | **2,31 N** | arrasto do duto e mais peso |
| Potência da bateria | ~550 W | **~940 W** | impulso por potência medido (~2,9 N/kW), não os 4 N/kW otimistas |
| Autonomia | ~30 min | **~16 min** | o conversor de alta tensão pesa 1,0 kg |
| Pele solar | sim | **não** | 135 W não compensam os 0,29 kg (ver §5.4) |
| Controlo | só plasma, zero peças móveis | **2 elevons com servos** | o plasma dá 1/4 da autoridade de rolamento necessária (§11) |

**Conclusão honesta:** o Silfo rev. B fecha, ou seja, voa no papel, mas durante ~16 minutos e ~7,7 km. A mesma asa com hélice voaria ~6 horas. O que o vento iónico oferece é silêncio e uma propulsão sem peças móveis, não eficiência.

---

## 1. Constantes e hipóteses principais

| Grandeza | Valor | Nota |
|---|---|---|
| Densidade do ar ρ | 1,225 kg/m³ | ISA, nível do mar, 15 °C |
| Viscosidade cinemática ν | 1,48 × 10⁻⁵ m²/s | |
| Mobilidade dos iões positivos μ | 2,0 × 10⁻⁴ m²/(V·s) | valor usado pelo MIT |
| Massa total | 4,0 kg | resultado do fecho de massa (§5.2) |
| CL de cruzeiro | 0,55 | margem de 1,35× sobre a velocidade de perda |
| CL máximo | 1,0 | ⚠️ perfil com reflexão, asa em flecha, Re ≈ 2,7 × 10⁵ |
| Eficiência de Oswald e | 0,75 | ⚠️ flecha + torção negativa + carga de asa voadora |
| Eficiência do conversor AT | 85 % | |
| Potência específica do conversor | 1,2 kW/kg | ⚠️ a hipótese com mais peso no resultado (§5.3) |
| Células | 21700 Li-ion, 250 Wh/kg, 70 g, 18 Wh | |

---

## 2. Geometria

A corda segue `c(s) = 0,22 + 0,40·(1 − |s|/2) + 0,28·exp(−(|s|/0,18)²)` m, com s de −2 a 2 m. O último termo é o corpo central integrado.

| Grandeza | Valor | Conta |
|---|---|---|
| Envergadura b | 4,00 m | |
| Área S | 1,769 m² | ∫c(s) ds = 1,680 (trapézio) + 0,28·0,18·√π = 0,089 (corpo central) |
| Alongamento AR | 9,04 | b²/S |
| AR efetivo com winglets | 10,33 | AR·(1 + 1,9·h/b), h = 0,30 m |
| Corda média aerodinâmica (MAC) | 0,499 m | ∫c² ds / S |
| Posição da MAC | y = 0,804 m | |
| Flecha do bordo de ataque | 27,9° | atan(0,53) |
| Espessura relativa média | 11,2 % | |
| Ponto neutro | 0,691 m atrás do nariz | ¼ da MAC |
| Centro de gravidade | 0,651 m atrás do nariz | margem estática de 8 % da MAC |

---

## 3. Aerodinâmica

### 3.1 Número de Reynolds
`Re = V·MAC/ν = 8,11 × 0,499 / 1,48×10⁻⁵ = 273 800`. É um regime de Reynolds baixo, com bolhas de separação laminar, por isso o arrasto de perfil é mais alto do que em aviões grandes.

### 3.2 Arrasto parasita (CD0), componente a componente

| Componente | Conta | CD0 |
|---|---|---|
| Asa | Cf · FF · (Swet/S) · bolha = 0,0050 × 1,240 × 2,04 × 1,15 | 0,0145 |
| Winglets | 0,006 × 1,15 × 2 × 0,096 m² / S | 0,0007 |
| Penalização do perfil com reflexão | | 0,0015 |
| Lábios da entrada, folgas | | 0,0010 |
| Carenagem do duto | 0,020 × 0,1105 m² | 0,0022 |
| **Total** | | **0,0200** |

O fator de forma vem de `FF = 1 + (0,6/0,3)·t/c + 100·(t/c)⁴` com t/c = 0,112.

### 3.3 Arrasto induzido
`k = 1/(π·e·AR_ef) = 1/(π × 0,75 × 10,33) = 0,0411`, logo `CD = 0,0200 + 0,0411·CL²`.

### 3.4 Polar a 4,0 kg

| V (m/s) | CL | CD | L/D | Arrasto (N) |
|---|---|---|---|---|
| 6,0 | 1,006 | 0,0616 | 16,3 | 2,40 |
| 7,0 | 0,739 | 0,0424 | 17,4 | 2,25 |
| **8,1 (cruzeiro)** | **0,550** | **0,0324** | **17,0** | **2,31** |
| 9,0 | 0,447 | 0,0282 | 15,8 | 2,48 |
| 10,0 | 0,362 | 0,0254 | 14,3 | 2,75 |

### 3.5 Velocidades características

| | Valor | Conta |
|---|---|---|
| Perda | 6,02 m/s | √(2W / (ρ·S·CLmax)) |
| L/D máximo | 17,4 a 7,2 m/s | 1/(2√(CD0·k)) |
| Potência mínima | 5,5 m/s | CL = √(3·CD0/k) |
| Descida mínima a planar | 0,36 m/s | D·V/W à velocidade de potência mínima |
| **Cruzeiro escolhido** | **8,1 m/s** | CL = 0,55, ou seja 1,35 × a velocidade de perda |

**Porque não voar à velocidade de L/D máximo?** Num propulsor iónico, o impulso por watt quase não depende da velocidade do avião: os iões andam a ~240 m/s dentro do campo elétrico (μ·E = 2×10⁻⁴ × 1,2 MV/m), muito mais depressa do que o ar. Por isso a potência é proporcional ao **impulso**, não a impulso × velocidade como numa hélice, e o ótimo seria voar a L/D máximo (7,2 m/s). Os 8,1 m/s escolhidos custam só 2 % mais impulso e dão margem contra rajadas e contra a perda.

---

## 4. Propulsor iónico

### 4.1 Física
1. **Início da descarga (lei de Peek)**, para um fio de raio r = 25 µm (fio de 0,05 mm):
   `E_on = 3,1×10⁶·(1 + 0,0308/√r) = 22,2 MV/m` à superfície do fio, e
   `V₀ = E_on·r·ln(2d/r) = 22,2×10⁶ × 25×10⁻⁶ × ln(960) = 3,81 kV`.
2. **Corrente (relação de Townsend)** por metro de fio: `I/L = C·V·(V − V₀)`, com
   `C = k_blind · 8π·ε₀·μ / (2·d²·ln(d/r)) = 4,0 × 10⁻¹² A/(V²·m)`.
3. **Impulso** por metro de fio: `T/L = (I/L)·d/μ · η_T`, com η_T = 0,70 para o arrasto dos coletores e as perdas na conduta.
4. **Impulso por potência:** `T/P = η_T·d/(μ·V)`. Não depende da corrente, só da distância e da tensão.

⚠️ **Calibração.** O modelo teórico puro dá ~8 N/m² por andar. O melhor resultado medido é ~26 N/m² com 10 andares, ou seja ~2,6 N/m² por andar (MIT, 2024). O fator de blindagem k_blind = 0,16 foi escolhido para o modelo bater com essa medição. Sem calibração, o projeto seria 3 vezes otimista.

### 4.2 Geometria de um andar

| | Valor |
|---|---|
| Distância emissor–coletor d | 12 mm |
| Passo entre andares | 21 mm (1,75·d) |
| Andares | 10, com 210 mm de comprimento total |
| Espaçamento entre fios | 12 mm, ~11 fios por andar em 13 cm de altura |
| Fio por andar | 9,2 m (92 m no total) |
| Tensão de faísca (estimada) | ~34 kV |

### 4.3 Curva do propulsor (duto de 0,1105 m²)

| kV | Impulso (N) | Potência (W) | Corrente (mA) | N/kW | N/m² |
|---|---|---|---|---|---|
| 9 | 0,72 | 155 | 17 | 4,67 | 6,5 |
| 12 | 1,52 | 435 | 36 | 3,50 | 13,8 |
| **14,3 (cruzeiro)** | **2,31** | **786** | **55** | **2,94** | **20,9** |
| 16,2 (subida) | 3,12 | 1 207 | 75 | 2,59 | 28,3 |
| 18 | 3,96 | 1 695 | 94 | 2,33 | 35,8 |

### 4.4 O jato e onde se perde a energia
- Aumento de pressão no duto: `Δp = T/A = 2,31/0,1105 = 20,9 Pa`. A pressão dinâmica do voo é 40,3 Pa.
- Velocidade do jato: `v_j = √(V² + 2Δp/ρ) = √(65,8 + 34,2) = 10,0 m/s`, só 1,9 m/s acima da velocidade de voo.
- **Eficiência propulsiva (Froude):** `2/(1 + v_j/V) = 0,90`. É excelente, melhor do que uma hélice.
- **Eficiência global:** `T·V/P = 2,31 × 8,11 / 786 = 2,4 %`. Coincide com os ~2,6 % do avião do MIT de 2018.
- **Onde se perdem os outros ~97 %?** Na deriva dos iões. Cada ião é travado pelo ar milhões de vezes e quase toda a energia elétrica vira calor no próprio ar, não movimento útil. É um limite físico, não de engenharia.

### 4.5 Ingestão da camada limite (BLI): ganho pequeno
A entrada fica a ~0,32 m do bordo de ataque da raiz. Aí, `Re_x = 172 700` e a camada limite tem ~10 mm (turbulenta) ou ~4 mm (laminar). O duto tem 130 mm de altura, por isso só ~8 % do ar que entra é ar lento da camada limite. **A esta escala o ganho é pequeno**, e o duto justifica-se sobretudo por proteger os elétrodos e caber na asa.

---

## 5. Estudos de compromisso

### 5.1 Área do duto (a 4,0 kg)
Mais área baixa a tensão, o que sobe o impulso por watt e alivia o conversor, mas acrescenta arrasto e peso.

| Área (m²) | CD0 | L/D | kV | N/kW | P bateria (W) | Conversor (kg) | Bateria (kg) | Autonomia (min) |
|---|---|---|---|---|---|---|---|---|
| 0,045 | 0,0187 | 17,7 | 20,8 | 2,02 | 1 303 | 1,41 | 1,06 | 9,3 |
| 0,075 | 0,0193 | 17,3 | 16,7 | 2,52 | 1 070 | 1,16 | 1,25 | 13,3 |
| **0,110** | **0,0200** | **17,0** | **14,3** | **2,94** | **938** | **1,01** | **1,31** | **15,9** |
| 0,130 | 0,0204 | 16,8 | 13,4 | 3,13 | 891 | 0,95 | 1,31 | 16,8 |

A curva achata a partir de ~0,11 m². Acima disso, o duto deixa de caber no corpo central sem uma corcunda grande, por isso **escolhe-se 0,85 × 0,13 m**.

### 5.2 Fecho de massa
Mais massa permite mais bateria, mas também pede mais impulso, que pede um conversor mais pesado.

| Massa (kg) | Cruzeiro (m/s) | Arrasto (N) | P bateria (W) | Conversor (kg) | Bateria (kg) | Autonomia (min) |
|---|---|---|---|---|---|---|
| 2,5 | 6,4 | 1,45 | 488 | 0,52 | 0,30 | 7,0 |
| 3,0 | 7,0 | 1,74 | 627 | 0,67 | 0,65 | 11,7 |
| 3,5 | 7,6 | 2,02 | 777 | 0,83 | 0,98 | 14,4 |
| **4,0** | **8,1** | **2,31** | **937** | **1,01** | **1,31** | **15,9** |
| 5,0 | 9,1 | 2,89 | 1 284 | 1,39 | 1,93 | 17,1 |
| 6,0 | 9,9 | 3,47 | 1 664 | 1,80 | 2,51 | 17,2 |

De 4 para 6 kg ganha-se só 1,3 minutos, com mais velocidade, mais esforço na estrutura e mais energia num impacto. **Escolhe-se 4,0 kg.**

### 5.3 O conversor de alta tensão manda em tudo

| Potência específica (kW/kg) | Conversor (kg) | Bateria (kg) | Autonomia (min) |
|---|---|---|---|
| 0,8 | 1,51 | 0,81 | 9,8 |
| **1,2** | **1,01** | **1,31** | **15,9** |
| 2,0 | 0,60 | 1,71 | 20,8 |
| 3,0 | 0,40 | 1,91 | 23,2 |

Duplicar a potência específica do conversor vale mais do que qualquer melhoria aerodinâmica. **Se houver uma área onde investir, é esta.**

### 5.4 Pele solar
Com 1,15 m² de células a 22 %, 800 W/m², perdas de 30 % pela curvatura e pelo ângulo, e MPPT a 95 %, a pele dá 135 W e pesa 0,29 kg.

| Configuração | Autonomia |
|---|---|
| Sem pele solar | **15,9 min** |
| Com pele solar, sem sol | 12,4 min |
| Com pele solar, sol pleno | 14,5 min |

135 W para ~940 W de consumo não chegam para pagar os 0,29 kg. **A pele solar sai.** Só voltaria a compensar com voos de horas, que este avião não consegue.

---

## 6. Ponto de projeto (rev. B)

| | Valor |
|---|---|
| Massa | 4,0 kg (W = 39,2 N), carga alar 22,2 N/m² |
| Velocidade de cruzeiro / de perda | 8,1 / 6,0 m/s |
| L/D de cruzeiro | 17,0 |
| Impulso de cruzeiro | 2,31 N a 14,3 kV, 55 mA |
| Potência na descarga | 786 W |
| Potência da bateria | 937 W (786/0,85 + 12 W de aviónica) |
| Impulso máximo | 3,12 N a 16,2 kV (1,35 × arrasto), 1,21 kW |
| Razão de subida máxima | 0,17 m/s |
| Autonomia | 15,9 min (bateria até 85 %) |
| Alcance | 7,7 km |
| Planeio sem motor | 1:17, descida mínima de 0,36 m/s (de 100 m: ~4,6 min no ar) |

---

## 7. Balanço de massa

| Componente | kg | Conta |
|---|---|---|
| Pele e núcleo de espuma | 0,588 | 0,30 kg/m² × 1,769 m² + winglets |
| Longarina de carbono | 0,287 | tubo Ø16 × 1 mm, 3,8 m, 1 600 kg/m³ |
| Conversor de alta tensão | 1,006 | 1,207 kW / 1,2 kW/kg |
| Elétrodos (10 andares) | 0,239 | 92 m × (0,1 g/m de fio + 2,5 g/m de coletor) |
| Paredes do duto | 0,282 | 0,4 kg/m² |
| Aviónica | 0,150 | controlador de voo, rádio, telemetria |
| Servos dos elevons | 0,040 | 2 × 20 g |
| Cablagem | 0,100 | |
| **Bateria** | **1,308** | o que sobra até 4,0 kg |
| **Total** | **4,000** | |

### 7.1 Bateria
16 células 21700 em **8S2P**:
- tensão nominal de 29,6 V, 10 Ah, 288 Wh;
- 245 Wh utilizáveis (85 %), que dão **15,7 min**;
- corrente de 937 W / 29,6 V = 31,7 A, ou seja 15,8 A por célula, dentro do limite de células de alta descarga.

---

## 8. Estrutura

| | Valor | Conta |
|---|---|---|
| Momento na raiz (1 g) | 16,7 N·m | W·b/(3π), carga elíptica |
| Momento de projeto | 74,9 N·m | × fator de carga 3 × segurança 1,5 |
| Tensão no tubo Ø16 × 1 mm | 450 MPa | M/Z, Z = 1,66 × 10⁻⁷ m³ |
| Tensão admissível do carbono | 600 MPa | margem de 1,33 |
| Flexão da ponta a 1 g | 123 mm | w·L⁴/(8EI), E = 120 GPa |

---

## 9. Estabilidade e compensação
- **Margem estática de 8 %** da MAC: o centro de gravidade fica a 0,651 m do nariz e o ponto neutro a 0,691 m. A bateria, a peça mais pesada, é o lastro que se move para afinar esta posição.
- **Linha de impulso:** o duto fica ~8 cm acima do centro de gravidade. Isso cria um momento de nariz para baixo de `2,31 × 0,08 = 0,185 N·m`, ou seja `ΔCm = 0,185/(q·S·MAC) = 0,0052`. Compensa-se com ~0,5° de elevon.
- O perfil com reflexão e a torção negativa de 3° nas pontas dão a estabilidade longitudinal sem cauda.

---

## 10. Controlo: porque é que o plasma sozinho não chega
Atuadores de plasma (DBD) nos painéis exteriores, de |s| = 0,8 a 1,9 m (0,385 m² por lado, braço de 1,29 m):
- ΔCL realista em escoamento colado: ~0,05 ⚠️
- momento de rolamento: `2·q·ΔCL·S_ctrl·y = 2 × 40,3 × 0,05 × 0,385 × 1,29 = 2,0 N·m`
- coeficiente: `ΔCl = 2,0/(q·S·b) = 0,0070`
- taxa de rolamento: `pb/2V = −ΔCl/Clp = 0,0156`, ou seja **3,6 °/s**

Para um avião ligeiro controlável pede-se `pb/2V ≥ 0,07`, que exigiria ΔCL ≈ 0,22, **4,5 vezes** mais do que o plasma dá.

**Solução rev. B:** elevons com 20 % da corda e eficácia τ ≈ 0,45. A 10° de deflexão dão `ΔCL ≈ 5,5 × 0,45 × 0,175 = 0,43` e `pb/2V ≈ 0,13`, mais do que suficiente. Os atuadores de plasma ficam como experiência, não como controlo principal. A propulsão continua sem peças móveis; o controlo passa a ter duas.

---

## 11. Comparações

| | Silfo rev. B (iónico) | Mesma asa com hélice | MIT 2018 |
|---|---|---|---|
| Potência da bateria em cruzeiro | 937 W | 41 W (hélice 75 %, motor 85 %) | — |
| Autonomia com a mesma energia | 15,9 min | ~6 h | ~12 s de voo demonstrado |
| Eficiência global | 2,4 % | ~64 % | ~2,6 % |
| Ruído | quase nulo | zumbido da hélice | quase nulo |

---

## 12. Sensibilidade

Autonomia (min) com a energia da rev. B, em função do impulso por potência do propulsor e do L/D:

| N/kW \ L/D | 14 | 16 | 18 | 20 |
|---|---|---|---|---|
| 2,0 | 9,0 | 10,2 | 11,5 | 12,8 |
| 2,7 | 12,1 | 13,8 | 15,5 | 17,2 |
| 4,0 | 17,8 | 20,3 | 22,8 | 25,3 |
| 6,0 | 26,5 | 30,2 | 33,9 | 37,5 |

Para chegar a 30 minutos são precisos **~6 N/kW**, o dobro do melhor medido, ou um conversor de ~3 kW/kg com ~4 N/kW.

---

## 13. O que testar primeiro na bancada
A [bancada](../bancada-ionica/) pode medir diretamente as três hipóteses com mais peso:
1. **Impulso por área por andar** (hipótese de 2,6 N/m²): medir com 1, 2 e 3 andares.
2. **Impulso por potência a 12–16 kV** (hipótese de ~2,9 N/kW).
3. **Fator η_T** (impulso real vs. ideal `I·d/μ`): comparar o impulso medido com a corrente medida.

Cada medição real substitui uma hipótese com ⚠️ no modelo.

## Fontes
- Xu et al., *Flight of an aeroplane with solid-state propulsion*, Nature, 2018.
- Gomez-Vega & Barrett, propulsores EAD de vários andares em conduta, AIAA Journal, 2024 (26 N/m²).
- Nelson & Drew, propulsores EAD em conduta, IEEE RA-L, 2024 (~18 N/m², ~2 mN/W).
- Peek, *Dielectric Phenomena in High-Voltage Engineering*, 1929 (lei do início da descarga).
- Raymer, *Aircraft Design: A Conceptual Approach* (método de cálculo do arrasto e dimensionamento).
