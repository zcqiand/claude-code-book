// 1. 路由级代码分割 (按需加载 dashboard)
const EmployeeDashboard = lazy(() => import("./pages/EmployeeDashboard"));
const ManagerDashboard  = lazy(() => import("./pages/ManagerDashboard"));
// Suspense 包裹路由, 加载时显示 fallback
<Suspense fallback={<div>加载中...</div>}>
  <Routes>
    <Route path="/employee" element={<EmployeeDashboard />} />
    <Route path="/manager"  element={<ManagerDashboard  />} />
  </Routes>
</Suspense>

// 2. Vite 构建时 tree-shaking (按需打包)
import { Button } from "antd";              -- 只打包 Button 组件
// 而非 import antd from "antd";            -- 打包整个 antd 库

// 3. 关键 CSS 内联
// vite.config.ts 配 build.cssCodeSplit: true, 按页面分割 CSS