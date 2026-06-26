-- 测试用户（假设 users 表由 Spring Security 初始化或先跑 auth migration）
INSERT INTO users (id, name, email, role, department) VALUES
    (1, '管理员',   'admin@example.com',   'admin',    '管理层'),
    (2, '王财务',   'wang@example.com',    'finance',  '财务部'),
    (3, '张经理',   'zhang@example.com',   'manager',  '工程部'),
    (4, '李员工',   'li@example.com',      'employee', '工程部');

-- 报销单（金额 3500 -- 走两级审批）
INSERT INTO expense_report (id, submitter_id, title, amount, category, status, description, created_at, updated_at)
VALUES (1, 4, '北京出差交通+住宿', 3500.00, 'travel', 'PENDING_FINANCE',
        '客户拜访三天', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

-- 经理已批准（金额 >= 1000，先走 MANAGER）
INSERT INTO approval_record (report_id, approver_id, level, action, comment, acted_at)
VALUES (1, 3, 'MANAGER', 'approve', '同意，费用合理', CURRENT_TIMESTAMP);

-- LLM 生成的审批意见（claude-opus-4-7）
INSERT INTO approval_opinion (report_id, approval_record_id, opinion_text, model,
                              prompt_tokens, completion_tokens, generated_at)
VALUES (1, 1,
        '李员工提交的差旅费报销单金额 3500 元，包含交通与住宿费用，附 3 张票据齐全，与申请事由一致。建议批准。',
        'claude-opus-4-7', 250, 80, CURRENT_TIMESTAMP);