import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import Login from './pages/Login';
import AdminPortal from './pages/AdminPortal';
import SpecialistPortal from './pages/SpecialistPortal';
import Header from './components/common/Header';
import Sidebar from './components/common/Sidebar';
import Layout from './components/common/Layout';

const App = () => {
    return (
        <Router>
            <Layout>
                <Header />
                <Sidebar />
                <Switch>
                    <Route path="/" exact component={Login} />
                    <Route path="/admin" component={AdminPortal} />
                    <Route path="/specialist" component={SpecialistPortal} />
                </Switch>
            </Layout>
        </Router>
    );
};

export default App;