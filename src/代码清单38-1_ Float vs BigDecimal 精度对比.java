double a = 0.1, b = 0.2;
System.out.println(a + b);                       -- 0.30000000000000004 (Float 经典 bug)

BigDecimal x = new BigDecimal("0.1"), y = new BigDecimal("0.2");
System.out.println(x.add(y));                    -- 0.3 (BigDecimal 精确)

BigDecimal price = new BigDecimal("458.00");
BigDecimal taxRate = new BigDecimal("0.06");
BigDecimal tax = price.multiply(taxRate);        -- 27.4800 (精确, scale=4)
BigDecimal total = price.add(tax);               -- 485.4800 (精确, scale=4)