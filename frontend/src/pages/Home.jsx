import { useEffect, useState } from "react";
import api from "../api/api";

function Home() {
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    api
      .get("/jobs/")
      .then((response) => {
        console.log(response.data);
        setJobs(response.data);
      })
      .catch((error) => {
        console.error(error);
      });
  }, []);

  return (
    <div>
      <h1>All Jobs</h1>

      {jobs.map((job) => (
        <div key={job.id}>
          <h3>{job.title}</h3>
          <p>{job.company}</p>
          <hr />
        </div>
      ))}
    </div>
  );
}

export default Home;