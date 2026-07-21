import { Navigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function ProtectedRoute({ children, allowedRoles = [] }) {
  const { user, loading } = useAuth();

  // Wait until authentication check completes
  if (loading) {
    return <h2>Loading...</h2>;
  }

  // User is not logged in
  if (!user) {
    return <Navigate to="/login" replace />;
  }

  // Check if the user's role is allowed
  if (
    allowedRoles.length > 0 &&
    !allowedRoles.includes(user.role)
  ) {
    return <h2>403 - Access Denied</h2>;
  }

  // User is authenticated and authorized
  return children;
}

export default ProtectedRoute;