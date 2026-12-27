# Static Control on the Moon: a first-order concept design

달에서 우주복·로버·장비의 정전기와 달먼지 부착을 줄이는 방법을 공개 자료와 단순 물리 모델로 정리한 개념설계입니다.

**This is an educational estimate, not flight hardware or a safety standard.** It was written with AI (Claude, Anthropic) and has not been reviewed by a spacecraft-charging engineer.

## 핵심 결과 (한국어 요약)

- **햇빛 아래:** 100V가 약 2.5ms 만에 빠져 큰 문제가 아님
- **영구 음영 지역:** 같은 100V가 빠지는 데 약 2분. 계속 움직이면 약 2분 만에 1,000V, 10분 만에 5,000V까지 쌓일 수 있음
- **접지봉은 거의 소용없음:** 달 흙은 전기가 잘 통하지 않아 1m를 박아도 전하가 빠지지 않음
- **제안:** 장비끼리 전기적으로 묶기 + 전하를 우주로 내보내는 방출기 + 먼지를 전기장으로 털어내는 차폐막
- 충전 전류와 먼지 부착력은 가정값이므로 방향을 보는 용도

## Proposed design

1. **Bond everything.** Connect suit, tools, rover and lander through static-dissipative paths, and equalize through a high resistance before contact. This limits sparks between objects; it does not remove net charge.
2. **Emit charge in shadow.** A 1 uA electron emitter sheds 100 V of negative charge in about 11 ms. Positive charge needs a plasma contactor or another source of electrons.
3. **Dust shield on critical surfaces.** Use a two-phase electrodynamic dust shield on visors, optics, radiators and solar panels, with vibration to loosen fine grains.
4. **Limit activity by voltage.** Measure body potential, and slow down or pause when it passes a set limit.

## Model results

| Case | Result |
|---|---|
| Shed 100 V in sunlight | 2.5 ms |
| Shed 100 V in deep shadow | 111 s |
| Shed 100 V in shadow with 1 uA emitter | 11 ms |
| Reach 1,000 V in shadow at 1 nA net charging | 2.1 min |
| Reach 5,000 V in shadow, stored energy | 10.3 min, 1.4 mJ |

Voltage growth is linear here. In reality it would slow as the object attracts more plasma current, so the long times are the least certain.

**Why not a grounding rod?** For a rod 1 m long and 1 cm in radius:

| Regolith conductivity | Rod resistance | Charge relaxation time |
|---|---|---|
| 1e-13 S/m | 7.9e12 ohm | 4.4 min |
| 1e-15 S/m | 7.9e14 ohm | 7.4 h |
| 1e-17 S/m | 7.9e16 ohm | 31 days |

Even in the best case, 1 nA through the rod would need about 7.9 kV.

**Dust shield**

| Drive | Field | Smallest grain lifted | Power |
|---|---|---|---|
| One-phase | 1 MV/m | 13 um | 0.1 W/m2 |
| Two-phase | 2 MV/m | 6.6 um | 0.4 W/m2 |

NASA's shield flew on Blue Ghost Mission 1 in 2025. It removed 97% of dust from a two-phase glass sample and 82% from a one-phase radiator sample. NASA attributes the gap mainly to the drive mode. The model agrees in direction only; it does not predict those percentages.

## Limits

- **Dust adhesion is the weakest input.** The model assumes surface roughness cuts adhesion to 1% of the smooth-contact value. A 2025 review gives microNewton-level adhesion for micron-size grains, roughly 1,000 times this model's value at 5 um. With that figure the shield alone could not lift such grains, which is why vibration is included.
- Charging current, shadow plasma current, body size, grain charge, electrode spacing, voltage and shield capacitance are **assumptions**, marked `[A]` in the code.
- The shadow current was chosen to be consistent with published discharge times of up to hundreds of seconds, so that match is not independent evidence.
- Not covered: solar storms, deep dielectric charging, emitter space-charge limits and hardware, materials, crew safety limits.

## Run

```
python lunar_static.py
```

Python 3 and no packages. Saved output: `results.txt`.

## Sources

- Dust shield flight results: [NASA NTRS 20250009407](https://ntrs.nasa.gov/citations/20250009407)
- Lunar surface charging and tribocharging: [NASA NTRS 20220007230](https://ntrs.nasa.gov/citations/20220007230)
- Regolith conductivity, permittivity, adhesion: [arXiv 2511.08503](https://arxiv.org/abs/2511.08503)
- Photoelectron current density: [arXiv 2410.05913](https://arxiv.org/abs/2410.05913) (search summary only)
- Discharge times in sunlight and shadow: [Rhodes, Farrell and McLain, drill tribocharging](https://doi.org/10.1093/mnras/stac369) (search summary only)

Relevant passages of the first three were read directly; none was reviewed in full.
