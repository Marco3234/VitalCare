import React, { useEffect, useState } from 'react';
import axios from 'axios';

const SubAdminManager = () => {
    const [subAdmins, setSubAdmins] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchSubAdmins = async () => {
            try {
                const response = await axios.get('/api/admin/subadmins/');
                setSubAdmins(response.data);
            } catch (err) {
                setError(err);
            } finally {
                setLoading(false);
            }
        };

        fetchSubAdmins();
    }, []);

    const handleDelete = async (id) => {
        try {
            await axios.delete(`/api/admin/subadmins/${id}/`);
            setSubAdmins(subAdmins.filter(subAdmin => subAdmin.id !== id));
        } catch (err) {
            setError(err);
        }
    };

    if (loading) return <div>Loading...</div>;
    if (error) return <div>Error: {error.message}</div>;

    return (
        <div>
            <h2>SubAdmin Management</h2>
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Username</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {subAdmins.map(subAdmin => (
                        <tr key={subAdmin.id}>
                            <td>{subAdmin.id}</td>
                            <td>{subAdmin.user.username}</td>
                            <td>
                                <button onClick={() => handleDelete(subAdmin.id)}>Delete</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default SubAdminManager;