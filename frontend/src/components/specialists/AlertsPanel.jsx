import React from 'react';

const AlertsPanel = ({ alerts }) => {
    return (
        <div className="alerts-panel">
            <h2>Alertas de Pacientes</h2>
            <ul>
                {alerts.map((alert, index) => (
                    <li key={index} className={`alert ${alert.level}`}>
                        <strong>{alert.patientName}</strong>: {alert.message}
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default AlertsPanel;