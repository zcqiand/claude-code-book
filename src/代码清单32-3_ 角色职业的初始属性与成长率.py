
from dataclasses import dataclass

@dataclass
class ClassStats:
    name: str
    base_hp: int
    base_mp: int
    base_atk: int
    base_def: int
    base_spd: int
    hp_growth: float  # 每级增长倍率
    mp_growth: float
    atk_growth: float
    def_growth: float
    spd_growth: float

CLASSES = {
    "warrior": ClassStats("战士", 120, 30, 15, 12, 8,
                          1.12, 1.05, 1.08, 1.10, 1.06),
    "mage":    ClassStats("法师", 70, 100, 20, 6, 10,
                          1.06, 1.15, 1.12, 1.04, 1.08),
    "ranger":  ClassStats("游侠", 90, 50, 12, 8, 15,
                          1.09, 1.10, 1.07, 1.07, 1.12),
}