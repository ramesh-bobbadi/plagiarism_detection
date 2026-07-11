import React from "react";

import Dashboard from "../components/Dashboard";
import Upload from "../components/Upload";
import CodePlagiarism from "../components/CodePlagiarism";
import AIDetection from "../components/AIDetection";
import PasteText from "../components/PasteText";
import Result from "../components/Result";
import Report from "../components/Report";

function Home() {
    return (
        <div className="container">

            <h1>Plagiarism & AI Detection System</h1>

            <Dashboard />

            {/* Document Plagiarism */}
            <Upload />

            {/* Source Code Plagiarism */}
            <CodePlagiarism />

            {/* AI Detection */}
            <AIDetection />

            {/* Paste Text */}
            <PasteText />

            {/* Result */}
            <Result />

            {/* Report */}
            <Report />

        </div>
    );
}

export default Home;