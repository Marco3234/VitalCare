import React from 'react';
import { useEffect, useState } from 'react';
import axios from 'axios';

const Dashboard = () => {
    const [analyticsData, setAnalyticsData] = useState(null);

    useEffect(() => {
        const fetchAnalyticsData = async () => {
            try {
                const response = await axios.get('/api/admin/analytics/');
                setAnalyticsData(response.data);
            } catch (error) {
                console.error('Error fetching analytics data:', error);
            }
        };

        fetchAnalyticsData();
    }, []);

    return (
        <div className="dashboard">
            <h1>Admin Dashboard</h1>
            {analyticsData ? (
                <div>
                    <h2>Analytics Overview</h2>
                    <p>Total Patients: {analyticsData.totalPatients}</p>
                    <p>Total Specialists: {analyticsData.totalSpecialists}</p>
                    <p>Active Alerts: {analyticsData.activeAlerts}</p>
                </div>
            ) : (
                <p>Loading analytics data...</p>
            )}
        </div>
    );
};

export default Dashboard;