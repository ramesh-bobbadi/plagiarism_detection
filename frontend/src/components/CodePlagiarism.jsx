import React, { useState } from "react";

function CodePlagiarism() {

    const [file1, setFile1] = useState(null);
    const [file2, setFile2] = useState(null);
    const [result, setResult] = useState(null);

    const checkPlagiarism = async () => {

        if (!file1 || !file2) {
            alert("Please select both source code files.");
            return;
        }

        const formData = new FormData();

        formData.append("file1", file1);
        formData.append("file2", file2);

        try {

            const response = await fetch(
                "http://127.0.0.1:8000/code-plagiarism/",
                {
                    method: "POST",
                    body: formData,
                }
            );

            const data = await response.json();

            console.log(data);

            setResult(data);

        } catch (error) {

            console.log(error);

            alert("Code plagiarism detection failed.");
        }
    };

    return (

        <div className="card">

            <h2>Source Code Plagiarism Detection</h2>

            <h4>Student Code</h4>

            <input
                type="file"
                accept=".java,.py,.cpp,.c,.js,.cs"
                onChange={(e) => setFile1(e.target.files[0])}
            />

            <br /><br />

            <h4>Reference Code</h4>

            <input
                type="file"
                accept=".java,.py,.cpp,.c,.js,.cs"
                onChange={(e) => setFile2(e.target.files[0])}
            />

            <br /><br />

            <button onClick={checkPlagiarism}>
                Check Code Plagiarism
            </button>

            {
                result && (

                    <div style={{marginTop:"30px"}}>

                        <h3>Analysis Result</h3>

                        <p>
                            <b>Student File :</b> {result.student_file}
                        </p>

                        <p>
                            <b>Reference File :</b> {result.reference_file}
                        </p>

                        <p>
                            <b>Comparison Type :</b> {result.comparison_type}
                        </p>

                        <p>
                            <b>Status :</b> {result.status}
                        </p>

                        <h2 style={{color:"red"}}>

                            Plagiarism Score : {result.plagiarism_score}%

                        </h2>

                    </div>

                )
            }

        </div>

    );

}

export default CodePlagiarism;