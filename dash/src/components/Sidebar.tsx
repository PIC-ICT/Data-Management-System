import React from 'react';

const Sidebar: React.FC = () => {
    return (
        <div className="col-md-3 col-lg-2 d-md-block bg-light sidebar p-3 min-vh-100">
            <h5 className="sidebar-heading d-flex justify-content-between align-items-center px-3 mt-4 mb-1 text-muted">
                <span>Navigation</span>
            </h5>
            <ul className="nav flex-column">
                <li className="nav-item">
                    <a className="nav-link active" href="/">
                        <i className="bi bi-house"></i> Home
                    </a>
                </li>
            </ul>
        </div>
    )
}

export default Sidebar;