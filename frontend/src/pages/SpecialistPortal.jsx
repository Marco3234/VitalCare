import React, { useEffect, useState, useContext } from 'react';
import { UserContext } from '../context/UserContext';
import PatientMonitoring from '../components/specialists/PatientMonitoring';
import AlertsPanel from '../components/specialists/AlertsPanel';
import SpecialistDashboard from '../components/specialists/SpecialistDashboard';

const SpecialistPortal = () => {
    const { user } = useContext(UserContext);
    const [patients, setPatients] = useState([]);
    const [alerts, setAlerts] = useState([]);

    useEffect(() => {
        // Fetch patients assigned to the specialist
        const fetchPatients = async () => {
            const response = await fetch(`/api/patients?specialistId=${user.id}`);
            const data = await response.json();
            setPatients(data);
        };

        // Fetch alerts for the specialist
        const fetchAlerts = async () => {
            const response = await fetch(`/api/alerts?specialistId=${user.id}`);
            const data = await response.json();
            setAlerts(data);
        };

        fetchPatients();
        fetchAlerts();
    }, [user.id]);

    return (
        <div>
            <h1>Specialist Portal</h1>
            <SpecialistDashboard patients={patients} />
            <PatientMonitoring patients={patients} />
            <AlertsPanel alerts={alerts} />
        </div>
    );
};

export default SpecialistPortal;