import React, { useState } from "react";

function PasteText() {

    const [content1, setContent1] = useState("");
    const [content2, setContent2] = useState("");
    const [type, setType] = useState("text");
    const [result, setResult] = useState(null);

    const checkPlagiarism = async () => {

        if (!content1 || !content2) {

            alert("Please enter both contents.");

            return;
        }

        try {

            const response = await fetch(
                "http://127.0.0.1:8000/paste-plagiarism/",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({

                        content1: content1,
                        content2: content2,
                        type: type

                    })

                }
            );

            const data = await response.json();

            setResult(data);

        }
        catch (error) {

            console.log(error);

            alert("Failed to check plagiarism.");

        }

    };

    return (

        <div className="card">

            <h2>Paste Plagiarism Detection</h2>

            <h4>Content 1</h4>

            <textarea

                rows="10"

                cols="70"

                value={content1}

                onChange={(e) => setContent1(e.target.value)}

                placeholder="Paste first document or source code..."

            />

            <br /><br />

            <h4>Content 2</h4>

            <textarea

                rows="10"

                cols="70"

                value={content2}

                onChange={(e) => setContent2(e.target.value)}

                placeholder="Paste second document or source code..."

            />

            <br /><br />

            <h4>Select Type</h4>

            <select

                value={type}

                onChange={(e) => setType(e.target.value)}

            >

                <option value="text">Document</option>

                <option value="code">Source Code</option>

            </select>

            <br /><br />

            <button onClick={checkPlagiarism}>

                Check Plagiarism

            </button>

            <br /><br />

            {
                result && (

                    <div>

                        <h3>Result</h3>

                        <p>

                            <b>Comparison Type :</b> {result.comparison_type}

                        </p>

                        <p>

                            <b>Plagiarism Score :</b> {result.plagiarism_score}%

                        </p>

                        <p>

                            <b>Status :</b> {result.status}

                        </p>

                    </div>

                )
            }

        </div>

    );

}

export default PasteText;