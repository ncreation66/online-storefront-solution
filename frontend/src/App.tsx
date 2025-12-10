import { BrowserRouter, Routes, Route } from "react-router-dom";
import { Home } from "./pages/Home";
import { StorefrontBuilder } from "./pages/StorefrontBuilder";
import { AdminDashboard } from "./pages/AdminDashboard";
import { NavBar } from "./components/NavBar";

export function App() {
  return (
    <BrowserRouter>
      <div className="app-shell">
        <NavBar />
        <main style={{ padding: "1rem" }}>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/builder" element={<StorefrontBuilder />} />
            <Route path="/admin" element={<AdminDashboard />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

