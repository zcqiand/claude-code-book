CREATE TABLE receipt (
    id            BIGSERIAL PRIMARY KEY,
    report_id     BIGINT NOT NULL REFERENCES expense_report(id),
    file_path     VARCHAR(500) NOT NULL,
    original_name VARCHAR(200),
    file_size     BIGINT,
    mime_type     VARCHAR(50),
    ocr_result    TEXT,
    uploaded_at   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_receipt_report FOREIGN KEY (report_id)
        REFERENCES expense_report(id) ON DELETE CASCADE
);
CREATE INDEX idx_receipt_report ON receipt(report_id);