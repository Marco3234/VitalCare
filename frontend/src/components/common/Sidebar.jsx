import React from 'react';
import { Link } from 'react-router-dom';

const Sidebar = () => {
    return (
        <div className="sidebar">
            <h2>VitalCare</h2>
            <ul>
                <li>
                    <Link to="/admin">Admin Portal</Link>
                </li>
                <li>
                    <Link to="/specialist">Specialist Portal</Link>
                </li>
                <li>
                    <Link to="/analytics">Analytics</Link>
                </li>
                <li>
                    <Link to="/patients">Patients</Link>
                </li>
                <li>
                    <Link to="/alerts">Alerts</Link>
                </li>
            </ul>
        </div>
    );
};

export default Sidebar;