BigDecimal a = new BigDecimal("100");           -- scale=0
BigDecimal b = new BigDecimal("100.00");        -- scale=2
a.equals(b);                                   -- false (scale 不同)
a.compareTo(b) == 0;                           -- true (数值相同)