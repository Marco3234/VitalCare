import React, { useEffect, useState } from 'react';
import axios from 'axios';

const PatientMonitoring = () => {
    const [patientData, setPatientData] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchPatientData = async () => {
            try {
                const response = await axios.get('/api/patient-data'); // Adjust the endpoint as necessary
                setPatientData(response.data);
            } catch (err) {
                setError(err);
            } finally {
                setLoading(false);
            }
        };

        fetchPatientData();
    }, []);

    if (loading) return <div>Loading...</div>;
    if (error) return <div>Error fetching patient data: {error.message}</div>;

    return (
        <div>
            <h2>Patient Monitoring</h2>
            <table>
                <thead>
                    <tr>
                        <th>Wearable ID</th>
                        <th>Heart Rate</th>
                        <th>Blood Pressure</th>
                        <th>Oxygen Saturation</th>
                        <th>Timestamp</th>
                    </tr>
                </thead>
                <tbody>
                    {patientData.map((data) => (
                        <tr key={data.wearable_id}>
                            <td>{data.wearable_id}</td>
                            <td>{data.heart_rate}</td>
                            <td>{data.blood_pressure}</td>
                            <td>{data.oxygen_saturation}</td>
                            <td>{new Date(data.timestamp).toLocaleString()}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default PatientMonitoring;