@RestController
@RequestMapping("/api/v1/reports")
@RequiredArgsConstructor
public class ExpenseReportController {

    private final ExpenseService expenseService;
    private final ApprovalService approvalService;

    @PostMapping
    @PreAuthorize("hasPermission(#submitterId, 'User', 'CREATE_REPORT')")
    public ExpenseReport create(@RequestBody CreateReportRequest req,
                                @AuthenticationPrincipal UserPrincipal principal) {
        return expenseService.create(req, principal.getId());
    }

    @PostMapping("/{id}/submit")
    @PreAuthorize("hasPermission(#id, 'ExpenseReport', 'SUBMIT_REPORT')")
    public ExpenseReport submit(@PathVariable Long id,
                                 @AuthenticationPrincipal UserPrincipal principal) {
        return expenseService.submit(id, principal.getId());
    }

    @PostMapping("/{id}/approve-as-manager")
    @PreAuthorize("hasPermission(#id, 'ExpenseReport', 'APPROVE_AS_MANAGER')")
    public ExpenseReport approveAsManager(@PathVariable Long id,
                                          @RequestParam(required = false) String comment,
                                          @AuthenticationPrincipal UserPrincipal principal) {
        return approvalService.approveAsManager(id, principal.getId(), comment);
    }

    @PostMapping("/{id}/approve-as-director")
    @PreAuthorize("hasPermission(#id, 'ExpenseReport', 'APPROVE_AS_DIRECTOR_FINANCE')")
    public ExpenseReport approveAsDirectorFinance(@PathVariable Long id,
                                                  @RequestParam(required = false) String comment,
                                                  @AuthenticationPrincipal UserPrincipal principal) {
        return approvalService.approveAsDirectorFinance(id, principal.getId(), comment);
    }
}