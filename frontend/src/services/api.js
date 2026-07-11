import axios from "axios";

// FastAPI Backend URL
const API = axios.create({
    baseURL: "http://127.0.0.1:8000",
});

// ---------------------------
// Upload File
// ---------------------------
export const uploadFile = async (file) => {

    const formData = new FormData();

    formData.append("file", file);

    const response = await API.post("/upload/", formData, {
        headers: {
            "Content-Type": "multipart/form-data",
        },
    });

    return response.data;
};

// ---------------------------
// Upload Text
// ---------------------------
export const uploadText = async (text) => {

    const response = await API.post("/upload/text", {
        text,
    });

    return response.data;
};

// ---------------------------
// Code Plagiarism Detection
// ---------------------------
export const checkCodePlagiarism = async (code) => {

    const response = await API.post("/plagiarism/code", {
        code,
    });

    return response.data;
};

// ---------------------------
// Script/Text Plagiarism
// ---------------------------
export const checkTextPlagiarism = async (text) => {

    const response = await API.post("/plagiarism/text", {
        text,
    });

    return response.data;
};

// ---------------------------
// AI Code Detection
// ---------------------------
export const detectAICode = async (code) => {

    const response = await API.post("/ai/code", {
        code,
    });

    return response.data;
};

// ---------------------------
// AI Text Detection
// ---------------------------
export const detectAIText = async (text) => {

    const response = await API.post("/ai/text", {
        text,
    });

    return response.data;
};

// ---------------------------
// Download Report
// ---------------------------
export const downloadReport = async (reportId) => {

    const response = await API.get(`/report/${reportId}`);

    return response.data;
};

export default API;