import { Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar";
import ProtectedRoute from "./components/ProtectedRoute";

import Home from "./pages/Home";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import JobDetails from "./pages/JobDetails";
import MyApplications from "./pages/MyApplications";

import AdminDashboard from "./pages/AdminDashboard";
import AddJob from "./pages/AddJob";
import EditJob from "./pages/EditJob";
import Applicants from "./pages/Applicants";

function App() {
  return (
    <>
      <Navbar />

      <Routes>
        {/* Public Routes */}
        <Route path="/" element={<Home />} />
        <Route path="/login" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/jobs/:id" element={<JobDetails />} />

        {/* Student Routes */}
        <Route
          path="/my-applications"
          element={
            <ProtectedRoute allowedRoles={["student"]}>
              <MyApplications />
            </ProtectedRoute>
          }
        />

        {/* Admin Routes */}
        <Route
          path="/admin"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <AdminDashboard />
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin/add-job"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <AddJob />
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin/edit-job/:id"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <EditJob />
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin/applicants/:jobId"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <Applicants />
            </ProtectedRoute>
          }
        />
      </Routes>
    </>
  );
}

export default App;