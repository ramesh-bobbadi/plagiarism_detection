import React from "react";

function Result(){

    return(

        <div className="card">

            <h2>Analysis Result</h2>

            <table>

                <tbody>

                    <tr>

                        <td>Plagiarism Score</td>

                        <td>0%</td>

                    </tr>

                    <tr>

                        <td>AI Detection</td>

                        <td>Human Written</td>

                    </tr>

                    <tr>

                        <td>Confidence</td>

                        <td>90%</td>

                    </tr>

                </tbody>

            </table>

        </div>

    );

}

export default Result;