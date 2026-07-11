import React from "react";

function History() {

    return (

        <div>

            <h1>Analysis History</h1>

            <table border="1" cellPadding="10">

                <thead>

                    <tr>

                        <th>File</th>

                        <th>Plagiarism</th>

                        <th>AI Detection</th>

                    </tr>

                </thead>

                <tbody>

                    <tr>

                        <td>sample.py</td>

                        <td>35%</td>

                        <td>Human</td>

                    </tr>

                </tbody>

            </table>

        </div>

    );

}

export default History;