import { Tabs } from "antd";
import UserManagement from "./admin/UserManagement";
import AuditLogViewer from "./admin/AuditLogViewer";

export default function AdminDashboard() {
  return (
    <div className="dashboard">
      <h1>系统管理</h1>
      <Tabs items={[
        { key: "users", label: "用户管理", children: <UserManagement /> },
        { key: "audit", label: "审计日志", children: <AuditLogViewer /> },
      ]} />
    </div>
  );
}