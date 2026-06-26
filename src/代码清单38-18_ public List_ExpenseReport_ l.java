public List<ExpenseReport> listForCurrentUser(Long userId) {
    User user = userRepo.findById(userId).orElseThrow();
    return switch (user.getRole()) {
        case ADMIN, FINANCE -> reportRepo.findAll(Sort.by(Sort.Direction.DESC, "createdAt"));
        case MANAGER -> reportRepo.findBySubmitterDepartment(user.getDepartment(),
                                                               Sort.by(Sort.Direction.DESC, "createdAt"));
        case EMPLOYEE -> reportRepo.findBySubmitterIdOrderByCreatedAtDesc(userId);
    };
}