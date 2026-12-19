# Silfo

[English](README.md) · **Português**

Investigação aberta sobre **propulsão eletroaerodinâmica (EAD)**, também chamada *vento iónico*: ar empurrado por eletricidade, sem hélices nem peças móveis.

O projeto tem duas partes:

| Pasta | O que é | Estado |
|---|---|---|
| [`silfo/`](silfo/) | **Silfo**, uma asa voadora de 4 m movida a vento iónico: página 3D interativa e modelo de dimensionamento (`silfo/calc/`) | Conceito, rev. B |
| [`docs/`](docs/) | Documento de projeto de engenharia, em [português](docs/silfo-projeto.pt.md) e [inglês](docs/silfo-design.md) | Calculado |
| [`bancada-ionica/`](bancada-ionica/) | **Propulsor de bancada**: propulsor iónico de 3 andares em conduta, numa célula de carga, medido por um Raspberry Pi Pico W | Em construção |

As duas páginas HTML estão em português. Para ver uma, descarrega o repositório e abre o `index.html` dela no navegador; a página do Silfo precisa de internet para a biblioteca 3D.

> ⚠️ **Alta tensão (10–30 kV).** Lê as [regras de segurança](#segurança) antes de construir seja o que for.

---

## Silfo, o conceito (rev. B)

Uma asa voadora sem cauda com um **duto dorsal central** que aloja um propulsor iónico de 10 andares: o ar entra por cima do corpo central e sai pelo bordo de fuga. Dimensionada com contas completas no **[documento de projeto](docs/silfo-projeto.pt.md)**, gerado por um modelo que se pode correr, [`silfo/calc/silfo_design.py`](silfo/calc/silfo_design.py).

| | |
|---|---|
| Envergadura / área / alongamento | 4,0 m / 1,77 m² / 9,0 |
| Massa | 4,0 kg (carga alar 22 N/m²) |
| Cruzeiro / perda | 8,1 / 6,0 m/s |
| L/D de cruzeiro | 17,0 |
| Propulsor | duto 0,85 × 0,13 m, 10 andares, 92 m de fio de 0,05 mm |
| Impulso de cruzeiro | 2,31 N a 14,3 kV, 55 mA |
| Potência da bateria | 937 W (8S2P, células 21700, 245 Wh úteis) |
| Autonomia / alcance | ~16 min / ~7,7 km |
| Eficiência global | 2,4 % (a versão com hélice gastaria 41 W e voaria ~6 h) |

**O que as contas mudaram face à primeira estimativa (rev. A):**
- A ranhura fina no bordo de fuga não cabia: só havia 0,020 m² dentro da espessura da asa, contra ~0,11 m² necessários. Passou a duto central.
- O fecho de massa mudou o ótimo de 3 kg para 4 kg.
- A pele solar saiu: 135 W não pagam 0,29 kg.
- O controlo só por plasma dá 1/4,5 da taxa de rolamento necessária, por isso a rev. B usa 2 elevons com servos. A propulsão continua sem peças móveis.
- A autonomia desceu de ~30 para ~16 min, porque o conversor de alta tensão pesa 1,0 kg.

**As alavancas que mais contam:**
- **Potência específica do conversor:** de 1,2 para 3 kW/kg, a autonomia passa de 16 para 23 min.
- **Impulso por potência:** 30 minutos exigem ~6 N/kW, o dobro do melhor medido. O limite físico é `T/P = η·d/(μ·V)`: abaixo de poucos kV o ar não ioniza, o que deixa a eficiência muito abaixo da de uma hélice.

---

## Propulsor de bancada

Uma conduta de acrílico de 3 mm, com 20 × 9 cm de secção e 28 cm de comprimento, com 3 andares. Em cada andar:
- **3 emissores:** fio de níquel-crómio (Ni80) de 0,1 mm a +25 kV.
- **3 coletores:** tubos de alumínio de 10 mm, 3 cm atrás dos emissores, ligados à terra.

```
  ar →  |  •    ●       •    ●       •    ●  |  → ar mais rápido
        |  •    ●       •    ●       •    ●  |
        |  •    ●       •    ●       •    ●  |
           3cm   5cm
        |<---------------- 28 cm ----------->|
   • emissor (NiCr 0,1 mm)   ● coletor (tubo Al Ø10 mm)
```

**Furação:** as duas paredes laterais furam-se juntas, para os furos ficarem alinhados.
- **Furos dos emissores:** Ø1 mm, a 3, 12 e 21 cm da entrada.
- **Furos dos tubos:** Ø10 mm, a 6,5, 15,5 e 24,5 cm da entrada.
- **Alturas:** todas as filas de furos ficam a 1,5, 4,5 e 7,5 cm.
- **Lados:** os fios dos emissores saem do lado da alta tensão; os tubos saem do lado da terra.

### Lista de material (~105 €)

| Material | Qtd. | Para quê | ≈ € |
|---|---|---|---|
| Placa de acrílico 3 mm, 50 × 50 cm | 1 | paredes e tampas da conduta | 12 |
| Tubo de alumínio Ø10 mm, 1 m | 2 | 9 coletores de 21 cm | 10 |
| Fio de níquel-crómio Ni80 0,1 mm | 1 bobine | emissores | 4 |
| Módulo de alta tensão DC 30 kV, entrada 12 V, ≤1 mA | 1 | alimentar os emissores | 20 |
| Fonte 12 V 2 A | 1 | alimentar o módulo | 8 |
| Conversor buck ajustável com voltímetro (LM2596) | 1 | regular a alta tensão | 4 |
| Cabo de silicone para alta tensão ≥30 kV, 2 m | 1 | ligações | 6 |
| Resistência AT 100 MΩ / 10 kV | 3 | divisor de tensão | 6 |
| Resistência AT 1 MΩ / 10 kV | 3 | limitar a corrente de faíscas | 4 |
| Resistências 30 kΩ 1%, 1 kΩ 1%, 2 × 10 kΩ | 4 | medição | 1 |
| Díodo BAT54S | 2 | proteção dos pinos do Pico | 1 |
| Descarregador de gás 90 V | 2 | proteção contra arcos | 2 |
| Célula de carga 1 kg + HX711 | 1 | impulso | 5 |
| Abraçadeiras metálicas 8–12 mm | 9 | ligar os tubos à terra | 3 |
| Fio de cobre 1,5 mm², 1 m | 1 | barramentos | 2 |
| Parafusos e porcas M3 de nylon | 20 | fixações isolantes | 3 |
| Cola epóxi 5 min e cola quente | 1 | montagem | 5 |
| MDF 20 × 30 cm | 2 | base e plataforma da balança | 4 |
| Cabo de madeira, fio e crocodilo | 1 | vara de descarga | 4 |
| Raspberry Pi Pico W, power bank USB | 1 + 1 | medição, isolamento | — |

Os preços são estimativas. Evita módulos anunciados como "400 kV": o número é falso e a corrente é desconhecida.

### Ligações

```
Fonte 12 V → conversor buck → módulo AT (+) → 3 × 1 MΩ → emissores
                                                    │
                    divisor 3 × 100 MΩ : 30 kΩ → GP26 (tensão)
coletores → shunt 1 kΩ → terra comum (AT −)
                └→ GP27 (corrente)
HX711: VCC 3V3, GND, DT → GP16, SCK → GP17
```

**O que significam os sinais:**
- **GP26 (tensão):** 30 kV nos emissores dão 3,0 V no pino.
- **GP27 (corrente):** 1 mA no shunt dá 1 V no pino. A corrente do divisor não passa no shunt, por isso só medes a corrente do próprio propulsor.

**Proteções do Pico:**
- Cada entrada nos pinos passa por 10 kΩ e por um BAT54S ligado a 3V3 e GND.
- Um descarregador de gás de 90 V fica em paralelo com a resistência de 30 kΩ e outro com o shunt, para um arco ir para a terra e não para o Pico.

O propulsor fica de pé na plataforma da balança, com a saída para cima. O ar sobe e o impulso empurra para baixo, por isso a balança mostra mais peso. As peças de alta tensão ficam fora da balança; só dois cabos soltos chegam ao propulsor.

### Firmware

[`bancada-ionica/firmware/main.py`](bancada-ionica/firmware/main.py) é MicroPython para o Pico W.

1. Instala o MicroPython no Pico W: segura BOOTSEL, liga o USB e arrasta o `.uf2` oficial para o disco que aparece.
2. No Thonny, muda a senha do WiFi e grava o ficheiro no Pico como `main.py`.
3. Desliga do portátil e alimenta o Pico pela power bank.
4. Liga-te à rede `bancada-ion` e abre `http://192.168.4.1`. A página mostra kV, mA, mN, W, mN/W e N/m², e pode gravar um registo em CSV.
5. Calibra: carrega em *Tara* sem nada na balança. Põe 10 moedas de 2 € (85 g), escreve 85 e carrega em *Calibrar*. A calibração fica gravada no Pico.

O firmware passa a verificação de sintaxe mas **ainda não foi testado em hardware real**.

### Protocolo de teste

1. Liga só o andar 1.
2. Põe o conversor buck no mínimo, liga e sobe devagar até aparecer corrente (início da descarga, cerca de 10–12 kV).
3. Confirma a polaridade às escuras. Um brilho violeta liso ao longo do fio é polaridade positiva, a certa. Pontinhos separados querem dizer negativa: troca os cabos do módulo.
4. Sobe a tensão em passos de ~2 kV e regista 10 s em cada passo.
5. Ao primeiro estalido ou faísca, desce 2 kV. Esse é o teu máximo.
6. Repete com 2 andares e depois com 3.
7. Regista o zero antes e depois de cada série. Se o zero mudar, essa série não conta.

**O que esperar.** O impulso é aproximadamente `T ≈ I·d/μ`, cerca de 0,15 N por mA com d = 3 cm. Uma fonte de 1 mA dá portanto no máximo ~15 g na balança, e na prática 3–10 g. Com uma fonte limitada em corrente, juntar andares não aumenta o impulso máximo, porque os andares dividem a mesma corrente. Permite chegar ao mesmo impulso com menos tensão.

### Segurança

- Usa uma fonte de alta tensão limitada a **1 mA ou menos**. Nunca acrescentes condensadores.
- **Nunca trabalhes sozinho.** Outra pessoa tem de saber onde está o interruptor.
- Desliga a ficha, espera 30 s e toca com a vara de descarga em emissores, barramentos e coletores **antes de mexer em qualquer coisa**.
- Mantém uma mão no bolso enquanto o circuito está ligado.
- Deixa 30 cm livres à volta do propulsor: nada de metal, papel ou cabos soltos.
- Alimenta o Pico com a power bank e fala com ele por WiFi. **Nunca o ligues ao portátil por USB com a alta tensão ligada.**
- Faz sessões curtas, com a janela aberta: a descarga produz ozono.
- Ninguém com pacemaker ou outro implante eletrónico perto da bancada.

---

## Fontes

- Xu et al., *Flight of an aeroplane with solid-state propulsion*, Nature, 2018: https://www.nature.com/articles/s41586-018-0707-9
- MIT AeroAstro, propulsores EAD de vários andares em conduta, 2024: https://aeroastro.mit.edu/?p=16933
- Nelson e Drew, propulsores EAD em conduta, IEEE RA-L, 2024: https://drl.ece.utah.edu/wp-content/uploads/sites/155/2023/08/RALHighARDucted.pdf
- NASA NTRS, aeronaves com propulsores MSD, 2025: https://ntrs.nasa.gov/citations/20250001538
- *Modeling of the flight performance of a plasma-propelled drone*, Drones, 2024: https://dx.doi.org/10.3390/drones8030114
