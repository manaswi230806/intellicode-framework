import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";
import { Cpu } from "lucide-react";

export default function TopNavbar() {
  const { logout, user } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
    <header className="h-16 border-b border-border bg-card flex items-center justify-between px-8">

      {/* Logo */}
      <Link
        to="/"
        className="flex items-center gap-3 hover:opacity-90 transition"
      >
        <div className="w-9 h-9 rounded-lg bg-accent/20 border border-accent/30 flex items-center justify-center">
          <Cpu className="w-4 h-4 text-accent" />
        </div>

        <div>
          <div className="text-sm font-bold text-text">
            IntelliCode
          </div>
          <div className="text-xs text-muted">
            AI Copilot
          </div>
        </div>
      </Link>

      {/* Navigation */}
      <div className="flex items-center gap-8">
        <Link
          to="/dashboard"
          className="text-muted hover:text-text transition-colors"
        >
          Dashboard
        </Link>

        <Link
          to="/upload"
          className="text-muted hover:text-text transition-colors"
        >
          New Analysis
        </Link>

        <Link
          to="/profile"
          className="text-muted hover:text-text transition-colors"
        >
          {user?.username || "Profile"}
        </Link>

        <button
          onClick={handleLogout}
          className="text-muted hover:text-red-400 transition-colors"
        >
          Logout
        </button>
      </div>
    </header>
  );
}