import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <nav
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        padding: "15px 40px",
        backgroundColor: "#2563eb",
        color: "white",
      }}
    >
      <div>
        <Link
          to="/"
          style={{
            color: "white",
            textDecoration: "none",
            fontSize: "22px",
            fontWeight: "bold",
          }}
        >
          Student Job Portal
        </Link>
      </div>

      <div
        style={{
          display: "flex",
          gap: "20px",
          alignItems: "center",
        }}
      >
        <Link
          to="/"
          style={{
            color: "white",
            textDecoration: "none",
          }}
        >
          Home
        </Link>

        {!user && (
          <>
            <Link
              to="/login"
              style={{
                color: "white",
                textDecoration: "none",
              }}
            >
              Login
            </Link>

            <Link
              to="/signup"
              style={{
                color: "white",
                textDecoration: "none",
              }}
            >
              Signup
            </Link>
          </>
        )}

        {user?.role === "student" && (
          <Link
            to="/my-applications"
            style={{
              color: "white",
              textDecoration: "none",
            }}
          >
            My Applications
          </Link>
        )}

        {user?.role === "admin" && (
          <Link
            to="/admin"
            style={{
              color: "white",
              textDecoration: "none",
            }}
          >
            Dashboard
          </Link>
        )}

        {user && (
          <>
            <span>Welcome, {user.full_name}</span>

            <button
              onClick={handleLogout}
              style={{
                backgroundColor: "#dc2626",
                color: "white",
                border: "none",
                padding: "8px 15px",
                borderRadius: "5px",
                cursor: "pointer",
              }}
            >
              Logout
            </button>
          </>
        )}
      </div>
    </nav>
  );
}

export default Navbar;