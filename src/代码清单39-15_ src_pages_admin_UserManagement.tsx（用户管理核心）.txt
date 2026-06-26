import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Table, Input, Select, Button, Modal, Form, message } from "antd";
import client from "../../api/client";

interface UserRow {
  id: number; name: string; email: string;
  role: "EMPLOYEE" | "MANAGER" | "FINANCE" | "ADMIN";
  department: string;
}

export default function UserManagement() {
  const [page, setPage] = useState(0);
  const [emailQuery, setEmailQuery] = useState("");
  const [deptQuery, setDeptQuery] = useState<string | undefined>();
  const [editing, setEditing] = useState<UserRow | null>(null);
  const queryClient = useQueryClient();

  // 列表查询
  const { data, isLoading } = useQuery({
    queryKey: ["admin-users", page, emailQuery, deptQuery],
    queryFn: async () => {
      const { data } = await client.GET("/api/v1/admin/users", {
        params: { query: {
          page, size: 20,
          email: emailQuery || undefined,
          department: deptQuery,
        }},
      });
      return data;
    },
  });

  // 角色修改 mutation
  const updateRole = useMutation({
    mutationFn: async (input: { userId: number; newRole: string; reason: string }) => {
      const { data, error } = await client.PUT("/api/v1/admin/users/{id}/role", {
        params: { path: { id: input.userId } },
        body: { role: input.newRole, changeReason: input.reason },
      });
      if (error) throw new Error("修改失败");
      return data;
    },
    onSuccess: () => {
      message.success("角色已修改");
      queryClient.invalidateQueries({ queryKey: ["admin-users"] });
      setEditing(null);
    },
  });

  return (
    <>
      {/* 搜索栏 */}
      <div style={{ marginBottom: 16, display: "flex", gap: 8 }}>
        <Input.Search
          placeholder="按邮箱搜索"
          value={emailQuery}
          onChange={(e) => setEmailQuery(e.target.value)}
          style={{ width: 240 }}
        />
        <Select
          placeholder="按部门筛选"
          allowClear
          value={deptQuery}
          onChange={setDeptQuery}
          style={{ width: 160 }}
          options={[
            { value: "工程部", label: "工程部" },
            { value: "市场部", label: "市场部" },
            { value: "财务部", label: "财务部" },
          ]}
        />
      </div>

      {/* 用户表格 */}
      <Table
        loading={isLoading}
        dataSource={data?.content ?? []}
        rowKey="id"
        pagination={{
          current: page + 1,
          total: data?.totalElements ?? 0,
          pageSize: 20,
          onChange: (p) => setPage(p - 1),
        }}
        columns={[
          { title: "ID", dataIndex: "id" },
          { title: "姓名", dataIndex: "name" },
          { title: "邮箱", dataIndex: "email" },
          { title: "部门", dataIndex: "department" },
          { title: "角色", dataIndex: "role", render: (r) => <Tag color="blue">{r}</Tag> },
          {
            title: "操作",
            render: (_, row) => (
              <Button size="small" onClick={() => setEditing(row)}>修改角色</Button>
            ),
          },
        ]}
      />

      {/* 角色修改二次确认弹窗 */}
      <Modal
        title="确认修改角色"
        open={!!editing}
        onCancel={() => setEditing(null)}
        onOk={() => {
          if (!editing) return;
          // 实际项目中表单收集新角色 + 原因, 此处简化
          updateRole.mutate({
            userId: editing.id,
            newRole: "MANAGER",
            reason: "晋升",
          });
        }}
      >
        {editing && (
          <Form layout="vertical">
            <Form.Item label="用户">
              <strong>{editing.name}（{editing.email}）</strong>
            </Form.Item>
            <Form.Item label="原角色">
              <Tag>{editing.role}</Tag>
            </Form.Item>
            <Form.Item label="新角色" required>
              {/* <Select> ... </Select> */}
            </Form.Item>
            <Form.Item label="变更原因" required>
              {/* <Input.TextArea rows={3} placeholder="必填, 用于审计追溯" /> */}
            </Form.Item>
          </Form>
        )}
      </Modal>
    </>
  );
}