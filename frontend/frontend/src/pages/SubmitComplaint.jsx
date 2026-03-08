import { useState } from "react";
import axios from "axios";

function SubmitComplaint() {

    const [text, setText] = useState("");
    const [location, setLocation] = useState("");

    const submit = async () => {

        await axios.post("http://127.0.0.1:8000/complaint", {
            text: text,
            location: location
        });

        alert("Complaint submitted");
    };

    return (
        <div className="formBox">

            <h2>Submit Complaint</h2>

            <textarea
                placeholder="Describe the Issue"
                value={text}
                onChange={(e) => setText(e.target.value)}
            />

            <input
                placeholder="Location"
                value={location}
                onChange={(e) => setLocation(e.target.value)}
            />

            <button className="btn" onClick={submit}>
                SUBMIT COMPLAINT
            </button>

        </div>
    );
}

export default SubmitComplaint;