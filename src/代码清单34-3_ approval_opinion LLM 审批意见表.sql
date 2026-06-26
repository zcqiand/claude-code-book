-- V3__add_approval_opinion.sql
CREATE TABLE approval_opinion (
    id                 BIGSERIAL PRIMARY KEY,
    report_id          BIGINT NOT NULL REFERENCES expense_report(id),
    approval_record_id BIGINT NOT NULL REFERENCES approval_record(id),
    opinion_text       TEXT NOT NULL,
    model              VARCHAR(50) NOT NULL,
    prompt_tokens      INTEGER,
    completion_tokens  INTEGER,
    generated_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);