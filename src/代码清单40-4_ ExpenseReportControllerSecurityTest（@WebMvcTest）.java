@WebMvcTest(ExpenseReportController.class)
@Import({ ExpensePermissionEvaluator.class, GlobalExceptionHandler.class })
class ExpenseReportControllerSecurityTest {

    @Autowired MockMvc mockMvc;
    @MockBean ExpenseService expenseService;

    @Test
    @WithMockUser(username = "employee", authorities = "ROLE_EMPLOYEE")
    void approveAsManager_asEmployee_returns403() throws Exception {
        mockMvc.perform(post("/api/v1/reports/1/approve-as-manager"))
            .andExpect(status().isForbidden());
    }

    @Test
    @WithMockUser(username = "manager", authorities = "ROLE_MANAGER")
    void approveAsManager_asManager_returns200() throws Exception {
        when(expenseService.approveAsManager(eq(1L), anyLong(), any()))
            .thenReturn(...);
        mockMvc.perform(post("/api/v1/reports/1/approve-as-manager"))
            .andExpect(status().isOk());
    }
}