import React from 'react';
import Dashboard from '../components/admin/Dashboard';
import SubAdminManager from '../components/admin/SubAdminManager';
import Analytics from '../components/admin/Analytics';
import { AuthContext } from '../context/AuthContext';

const AdminPortal = () => {
    const { user } = React.useContext(AuthContext);

    return (
        <div>
            <h1>Admin Portal</h1>
            {user && user.role === 'Admin' && (
                <>
                    <Dashboard />
                    <SubAdminManager />
                    <Analytics />
                </>
            )}
            {user && user.role === 'SubAdmin' && (
                <>
                    <SubAdminManager />
                    <Analytics />
                </>
            )}
        </div>
    );
};

export default AdminPortal;