@Entity
public class ExpenseReport {
    @Column(precision = 12, scale = 2)
    private Double amount;                        -- 反例: 绝不用 Double
}