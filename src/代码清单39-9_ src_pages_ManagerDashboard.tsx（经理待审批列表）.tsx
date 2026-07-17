import { useQuery } from "@tanstack/react-query";
import client from "../api/client";
import { useAuth } from "../auth/useAuth";

export default function ManagerDashboard() {
  const { user } = useAuth();

  const { data, isLoading, error } = useQuery({
    queryKey: ["pending-reports"],
    queryFn: async () => {
      const { data } = await client.GET("/api/v1/reports", {
        params: { query: { status: "SUBMITTED", managerId: user?.id } },
      });
      return data;
    },
  });

  if (isLoading) return <p>加载中...</p>;
  if (error) return <p>加载失败: {String(error)}</p>;

  return (
    <div className="dashboard">
      <h1>{user?.name} 的审批工作台</h1>
      <table>
        <thead>
          <tr><th>标题</th><th>金额</th><th>费用类型</th><th>提交人</th><th>操作</th></tr>
        </thead>
        <tbody>
          {data?.map((report) => (
            <tr key={report.id}>
              <td>{report.title}</td>
              <td>¥{report.amount}</td>
              <td>{report.category}</td>
              <td>{report.submitterName}</td>
              <td>
                <button onClick={() => approve(report.id)}>批准</button>
                <button onClick={() => reject(report.id)}>驳回</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}