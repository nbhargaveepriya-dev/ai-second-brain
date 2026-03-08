import axios from "axios";

const API = axios.create({
    baseURL: "http://127.0.0.1:8000"
});

export const submitComplaint = async (data) => {
    return await API.post("/complaint", data);
};

export const getComplaints = async () => {
    return await API.get("/complaints");
};