import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { useAuth } from "./auth/useAuth";
import Login from "./pages/Login";
import EmployeeDashboard from "./pages/EmployeeDashboard";
import ManagerDashboard from "./pages/ManagerDashboard";
import FinanceDashboard from "./pages/FinanceDashboard";
import AdminDashboard from "./pages/AdminDashboard";

function RequireRole({ role, children }: { role: string; children: React.ReactNode }) {
  const { user } = useAuth();
  if (!user) return <Navigate to="/login" replace />;
  if (user.role !== role) return <Navigate to={`/${user.role.toLowerCase()}`} replace />;
  return <>{children}</>;
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/employee" element={
          <RequireRole role="EMPLOYEE"><EmployeeDashboard /></RequireRole>
        } />
        <Route path="/manager" element={
          <RequireRole role="MANAGER"><ManagerDashboard /></RequireRole>
        } />
        <Route path="/finance" element={
          <RequireRole role="FINANCE"><FinanceDashboard /></RequireRole>
        } />
        <Route path="/admin" element={
          <RequireRole role="ADMIN"><AdminDashboard /></RequireRole>
        } />
        <Route path="/" element={<Navigate to="/login" replace />} />
      </Routes>
    </BrowserRouter>
  );
}