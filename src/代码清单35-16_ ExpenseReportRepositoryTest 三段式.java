@DataJpaTest
@AutoConfigureTestDatabase(replace = Replace.ANY)
@ActiveProfiles("test")
class ExpenseReportRepositoryTest {

    @Autowired ExpenseReportRepository repo;
    @Autowired TestEntityManager em;

    @Test
    void findByStatus_returnsOnlyMatching() {
        // Given
        em.persist(ExpenseReport.builder().submitterId(1L).title("A")
            .amount(new BigDecimal("500")).category("travel").status(ExpenseStatus.DRAFT).build());
        em.persist(ExpenseReport.builder().submitterId(1L).title("B")
            .amount(new BigDecimal("1500")).category("office").status(ExpenseStatus.SUBMITTED).build());
        em.persist(ExpenseReport.builder().submitterId(2L).title("C")
            .amount(new BigDecimal("800")).category("travel").status(ExpenseStatus.DRAFT).build());

        // When
        List<ExpenseReport> drafts = repo.findByStatus(ExpenseStatus.DRAFT);

        // Then
        assertThat(drafts).hasSize(2);
        assertThat(drafts).extracting(ExpenseReport::getTitle).containsExactlyInAnyOrder("A", "C");
    }

    @Test
    void findByAmountGreaterThanEqual_thresholdRespected() {
        em.persist(ExpenseReport.builder().submitterId(1L).title("small")
            .amount(new BigDecimal("500")).category("travel").status(ExpenseStatus.DRAFT).build());
        em.persist(ExpenseReport.builder().submitterId(2L).title("big")
            .amount(new BigDecimal("3500")).category("travel").status(ExpenseStatus.SUBMITTED).build());

        List<ExpenseReport> bigOnes = repo.findByAmountGreaterThanEqual(new BigDecimal("1000"));
        assertThat(bigOnes).hasSize(1);
        assertThat(bigOnes.get(0).getTitle()).isEqualTo("big");
    }
}