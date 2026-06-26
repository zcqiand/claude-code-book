-- V2__add_approval_record.sql
CREATE TABLE approval_record (
    id          BIGSERIAL PRIMARY KEY,
    report_id   BIGINT NOT NULL REFERENCES expense_report(id),
    approver_id BIGINT NOT NULL REFERENCES users(id),
    level       VARCHAR(20) NOT NULL,
    action      VARCHAR(20) NOT NULL,
    comment     TEXT,
    acted_at    TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_approval_record_report ON approval_record(report_id);