import React, { useEffect, useState } from 'react';
import { getAssignedPatients } from '../../services/api';
import PatientCard from './PatientCard';

const SpecialistDashboard = () => {
    const [patients, setPatients] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchPatients = async () => {
            try {
                const data = await getAssignedPatients();
                setPatients(data);
            } catch (error) {
                console.error("Error fetching patients:", error);
            } finally {
                setLoading(false);
            }
        };

        fetchPatients();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    return (
        <div>
            <h1>Specialist Dashboard</h1>
            <div className="patient-list">
                {patients.length > 0 ? (
                    patients.map(patient => (
                        <PatientCard key={patient.id} patient={patient} />
                    ))
                ) : (
                    <p>No patients assigned.</p>
                )}
            </div>
        </div>
    );
};

export default SpecialistDashboard;