CREATE TABLE audit_log (
    id        BIGSERIAL PRIMARY KEY,
    report_id BIGINT REFERENCES expense_report(id),
    actor_id  BIGINT NOT NULL REFERENCES users(id),
    action    VARCHAR(50) NOT NULL,
    detail    TEXT,
    acted_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_audit_log_report ON audit_log(report_id);
CREATE INDEX idx_audit_log_actor ON audit_log(actor_id);
CREATE INDEX idx_audit_log_acted_at ON audit_log(acted_at);