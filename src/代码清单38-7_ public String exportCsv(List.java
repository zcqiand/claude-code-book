public String exportCsv(List<?> rows) {
    if (rows.isEmpty()) return "";
    var sample = rows.get(0);
    var fields = sample.getClass().getRecordComponents();         -- Java 17 record 反射
    StringBuilder sb = new StringBuilder();
    sb.append(fields.stream().map(c -> c.getName()).collect(Collectors.joining(","))).append("\n");
    for (var row : rows) {
        sb.append(fields.stream()
            .map(c -> escapeCsv(String.valueOf(c.getAccessor().invoke(row))))
            .collect(Collectors.joining(","))).append("\n");
    }
    return sb.toString();
}

private String escapeCsv(String value) {
    if (value.contains(",") || value.contains("\"") || value.contains("\n")) {
        return "\"" + value.replace("\"", "\"\"") + "\"";
    }
    return value;
}