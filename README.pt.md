# Silfo

[English](README.md) · **Português**

Investigação aberta sobre **propulsão eletroaerodinâmica (EAD)**, também chamada *vento iónico*: ar empurrado por eletricidade, sem hélices nem peças móveis.

O projeto tem duas partes:

| Pasta | O que é | Estado |
|---|---|---|
| [`silfo/`](silfo/) | **Silfo**, o conceito de uma asa voadora de 4 m movida a vento iónico, numa página 3D interativa | Conceito |
| [`bancada-ionica/`](bancada-ionica/) | **Propulsor de bancada**: propulsor iónico de 3 andares em conduta, numa célula de carga, medido por um Raspberry Pi Pico W | Em construção |

As duas páginas HTML estão em português. Para ver uma, descarrega o repositório e abre o `index.html` dela no navegador; a página do Silfo precisa de internet para a biblioteca 3D.

> ⚠️ **Alta tensão (10–30 kV).** Lê as [regras de segurança](#segurança) antes de construir seja o que for.

---

## Silfo, o conceito

Uma asa voadora sem cauda, com uma "ranhura iónica" fina ao longo do bordo de fuga, no lugar das hélices.

| | |
|---|---|
| Envergadura / área de asa | 4,0 m / 1,68 m² |
| Massa | 3,0 kg |
| Velocidade de cruzeiro | 7 m/s (25 km/h) |
| Impulso necessário | ~1,9 N (L/D ≈ 16) |
| Potência tirada da bateria | ~550 W |
| Autonomia | ~30 min só com bateria, ~40 min com pele solar |
| Peças móveis | 0 |

**As ideias, e até que ponto cada uma está provada:**
- **Propulsor de vários andares em conduta.** Cada andar volta a acelerar o ar. *Demonstrado em bancada (MIT, 2024).*
- **Ranhura embutida no bordo de fuga.** Engole o ar lento da camada limite, por isso não há elétrodos pendurados ao vento. *Conceito.*
- **Atuadores de plasma para arfagem e rolamento** (descarga de barreira dielétrica, DBD), sem superfícies de controlo. *Os atuadores estão provados; um avião inteiro controlado assim é conceito.*
- **Guinada por impulso diferencial** entre segmentos independentes da ranhura. *Conceito.*
- **Pele solar flexível.** *Tecnologia comercial.*
- **Longarinas de carbono que servem também de terra dos coletores.** *Conceito.*

**O que ainda é ficção científica:**
- Só cerca de 2–3% da energia da bateria vira impulso útil. Uma hélice faz o mesmo trabalho com cerca de 20× menos energia.
- O melhor impulso por área (26 N/m²) foi medido com o propulsor parado. Em voo pode ser menor.
- Ar húmido e chuva provocam arcos elétricos.
- A descarga produz ozono e NOx.
- Um conversor leve de 30–40 kV é a peça mais difícil de construir.

O limite de eficiência vem de `impulso / potência = d / (μ·V)`, em que d é a distância entre elétrodos, μ a mobilidade dos iões e V a tensão. Abaixo de ~10–12 kV o ar não ioniza, o que deixa a eficiência muito abaixo da de uma hélice.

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
