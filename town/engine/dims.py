"""Размеры скелетов (без scipy — подключается и в Blender)."""
DIM=dict(hipz=2.72,hipw=.5,th=1.24,sh=1.18,ank=.30,waist=.55,shx=1.10,shz=1.78,ua=1.0,fa=1.02,neck=2.1)
def dim(**k): d=dict(DIM); d.update(k); return d
D_H=dim(); D_DOG=dim(hipz=1.55,th=.68,sh=.60,ank=.27,hipw=.45,shz=1.7,neck=2.0); D_BIG=dim(shx=1.3,hipw=.62,ua=1.05,fa=1.1)
D_KID=dim(); D_MON0=dim(shx=1.15,ua=1.45,fa=1.4,hipz=2.85,th=1.32,sh=1.23,hipw=.55); D_MON=dim(src=D_MON0,shx=1.15,ua=1.72,fa=1.68,hipz=3.55,th=1.67,sh=1.58,hipw=.55,shz=2.12,neck=2.46,waist=.7)

D_PICK=dim(src=D_MON0,shx=1.12,ua=1.42,fa=1.40,hipz=2.75,th=1.27,sh=1.20,hipw=.58,shz=1.95,neck=2.35,waist=.75)
D_MOON=dim(hipz=1.95,hipw=.62,th=.86,sh=.80,ank=.30,waist=.5,shx=2.10,shz=1.75,ua=1.15,fa=1.10,neck=1.4)
# серия 08
D_KOS=dim(src=D_MON0,shx=1.38,ua=1.70,fa=1.62,hipz=3.11,th=1.45,sh=1.36,hipw=.66,shz=2.2,neck=2.5,waist=.78)
D_ZEL=dim(src=D_MON0,shx=1.08,ua=1.60,fa=1.55,hipz=3.25,th=1.52,sh=1.43,hipw=.48,shz=2.0,neck=2.45,waist=.7)
D_RYZ=dim(src=D_MON0,shx=1.62,ua=1.45,fa=1.42,hipz=2.36,th=1.08,sh=.98,hipw=.80,shz=2.15,neck=2.3,waist=.8)
# серия 10
D_BOB=dim(src=D_MON0,shx=1.50,ua=1.62,fa=1.58,hipz=2.55,th=1.17,sh=1.08,hipw=.74,shz=2.15,neck=2.35,waist=.78)
# серия 11
D_MOR=dim(shx=1.30,hipw=.62,ua=1.05,fa=1.10)
# серия 12
D_ROB=dim(shx=1.46,hipw=.70,ua=1.10,fa=1.12)
# серия 13
D_NASH=dim(src=D_MON0,shx=1.22,ua=1.36,fa=1.32,hipz=2.92,th=1.34,sh=1.28,hipw=.58,shz=2.0,neck=2.35,waist=.72)
D_WOLF=dim(src=D_MON0,shx=1.44,ua=1.75,fa=1.70,hipz=3.20,th=1.49,sh=1.41,hipw=.64,shz=2.2,neck=2.5,waist=.78)
# серия 14
D_GOD=dim(src=D_MON0,shx=1.72,ua=1.56,fa=1.50,hipz=2.55,th=1.17,sh=1.08,hipw=.84,shz=2.30,neck=2.55,waist=.80)
D_NOV=dim(src=D_MON0,shx=1.08,ua=.86,fa=.82,hipz=1.52,th=.64,sh=.58,hipw=.50,shz=1.30,neck=1.45,waist=.55)
# серия 15
D_KROT=dim(src=D_MON0,shx=1.50,ua=1.44,fa=1.40,hipz=2.50,th=1.14,sh=1.06,hipw=.74,shz=2.15,neck=2.35,waist=.78)

D_HUD=dim(src=D_MON0,shx=.66,ua=1.34,fa=1.30,hipz=2.90,th=1.34,sh=1.28,hipw=.34,shz=1.80,neck=2.20,waist=.70)      # 17: худой регистратор
# серия 18: монстры из-под кровати
D_TAP=dim(src=D_MON0,shx=1.12,ua=1.04,fa=1.00,hipz=1.72,th=.76,sh=.70,hipw=.56,shz=1.55,neck=1.72,waist=.62)      # мой: пушистый, в ночном колпаке
D_HOM=dim(src=D_MON0,shx=1.10,ua=.92,fa=.88,hipz=1.50,th=.64,sh=.60,hipw=.54,shz=1.45,neck=1.60,waist=.58)       # Тимкин: с хомяка
D_BOR=dim(src=D_MON0,shx=1.62,ua=1.62,fa=1.56,hipz=2.62,th=1.20,sh=1.11,hipw=.82,shz=2.25,neck=2.45,waist=.80)   # Борька: большой и старый
# серии 19+: снеговик, пар, лавёнок, лифт, новенький
D_SNOW=dim(src=D_MON0,shx=1.06,ua=1.0,fa=.98,hipz=1.62,th=.70,sh=.62,hipw=.48,shz=1.72,neck=2.05,waist=.62)
D_LAV=D_HOM; D_LIFT=D_BOR; D_SEA=D_BOR; D_COUR=D_NASH
D_NVK=dim(src=D_MON0,shx=1.42,ua=1.36,fa=1.32,hipz=2.30,th=1.04,sh=.96,hipw=.72,shz=2.05,neck=2.25,waist=.74)
