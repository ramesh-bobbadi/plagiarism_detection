import React, { useState } from "react";

function AIDetection() {

    const [file, setFile] = useState(null);
    const [result, setResult] = useState(null);

    const handleDetect = async () => {

        if (!file) {
            alert("Please select a file.");
            return;
        }

        const formData = new FormData();
        formData.append("file", file);

        try {

            const response = await fetch(
                "http://127.0.0.1:8000/ai/",
                {
                    method: "POST",
                    body: formData,
                }
            );

            const data = await response.json();

            console.log(data);

            setResult(data);

        } catch (error) {

            console.error(error);

            alert("AI Detection Failed");
        }
    };

    return (

        <div className="card">

            <h2>AI Detection</h2>

            <input
                type="file"
                onChange={(e) => setFile(e.target.files[0])}
            />

            <br /><br />

            <button onClick={handleDetect}>
                Detect AI
            </button>

            <br /><br />

            {
                result && (

                    <div>

                        <h3>Analysis Result</h3>

                        <p>
                            <b>Filename :</b> {result.filename}
                        </p>

                        <p>
                            <b>AI Detection :</b> {result.ai_detection}
                        </p>

                        <p>
                            <b>Confidence :</b> {result.confidence}%
                        </p>

                        {result.ai_score !== undefined && (
                            <p>
                                <b>AI Score :</b> {result.ai_score}
                            </p>
                        )}

                        {result.reasons && result.reasons.length > 0 && (
                            <>
                                <h4>Reasons</h4>

                                <ul>
                                    {result.reasons.map((reason, index) => (
                                        <li key={index}>{reason}</li>
                                    ))}
                                </ul>
                            </>
                        )}

                    </div>

                )
            }

        </div>

    );

}

export default AIDetection;