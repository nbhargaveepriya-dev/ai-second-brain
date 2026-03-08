function Dashboard() {

    return (
        <div>

            <h1>Admin Dashboard</h1>

            <div className="cards">

                <div className="card">
                    <h2>120</h2>
                    <p>Total Complaints</p>
                </div>

                <div className="card">
                    <h2>32</h2>
                    <p>High Urgency</p>
                </div>

                <div className="card">
                    <h2>70</h2>
                    <p>Resolved</p>
                </div>

                <div className="card">
                    <h2>50</h2>
                    <p>Pending</p>
                </div>

            </div>

        </div>
    );
}

export default Dashboard;