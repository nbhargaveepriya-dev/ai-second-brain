import React from "react";

const Home = ({ setPage }) => {
    return (
        <div>

            <div className="hero">
                <h1>Civic Issue Reporting Portal</h1>
                <p>Help improve your city by reporting civic problems quickly.</p>

                <button onClick={() => setPage("submit")}>
                    REPORT ISSUE
                </button>

                <button onClick={() => setPage("dashboard")}>
                    VIEW DASHBOARD
                </button>
            </div>

            <div className="cards">

                <div className="card">
                    <h2>120</h2>
                    <p>Total Complaints</p>
                </div>

                <div className="card">
                    <h2>70</h2>
                    <p>Resolved</p>
                </div>

                <div className="card">
                    <h2>32</h2>
                    <p>High Urgency</p>
                </div>

                <div className="card">
                    <h2>50</h2>
                    <p>Pending</p>
                </div>

            </div>

        </div>
    );
};

export default Home;