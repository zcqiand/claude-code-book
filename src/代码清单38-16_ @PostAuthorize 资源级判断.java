@GetMapping("/{id}")
@PostAuthorize("hasPermission(returnObject, 'VIEW_OWN_REPORTS')")             // 查出来后再判断
public ExpenseReport getById(@PathVariable Long id) {
    return reportRepo.findById(id).orElseThrow();
}