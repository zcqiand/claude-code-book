@GetMapping
@PostFilter("hasPermission(filterObject, 'VIEW_OWN_REPORTS')")
public List<ExpenseReport> list() {
    return reportRepo.findAll();
}