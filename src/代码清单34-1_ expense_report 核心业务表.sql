-- V1__init_expense_report.sql
CREATE TABLE expense_report (
    id              BIGSERIAL PRIMARY KEY,
    submitter_id    BIGINT NOT NULL REFERENCES users(id),
    title           VARCHAR(200) NOT NULL,
    amount          NUMERIC(12, 2) NOT NULL,
    category        VARCHAR(50) NOT NULL,
    status          VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
    description     TEXT,
    rejected_reason TEXT,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_expense_report_submitter ON expense_report(submitter_id);
CREATE INDEX idx_expense_report_status ON expense_report(status);