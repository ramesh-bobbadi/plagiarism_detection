import React, { useState } from "react";

function Upload() {

  const [file1, setFile1] = useState(null);
  const [file2, setFile2] = useState(null);
  const [result, setResult] = useState(null);

  const handleUpload = async () => {

    if (!file1 || !file2) {
      alert("Please select both files.");
      return;
    }

    const formData = new FormData();
    formData.append("file1", file1);
    formData.append("file2", file2);

    try {

      const response = await fetch("http://127.0.0.1:8000/plagiarism/", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      console.log(data);

      setResult(data);

    } catch (error) {
      console.log(error);
      alert("Failed to compare files.");
    }
  };

  return (

    <div className="card">

      <h2>Plagiarism Detection</h2>

      <p><b>Student File</b></p>

      <input
        type="file"
        onChange={(e) => setFile1(e.target.files[0])}
      />

      <br /><br />

      <p><b>reference file</b></p>

      <input
        type="file"
        onChange={(e) => setFile2(e.target.files[0])}
      />

      <br /><br />

      <button onClick={handleUpload}>
        Check Plagiarism
      </button>

      <br /><br />

      {result && (

        <div>

          <h3>Analysis Result</h3>

          <p>
            <b>Student File:</b> {result.file1}
          </p>

          <p>
            <b>reference file:</b> {result.file2}
          </p>

          <h2 style={{ color: "red" }}>
            Plagiarism Score : {result.plagiarism_score}%
          </h2>

        </div>

      )}

    </div>

  );

}

export default Upload;