import React, { PropsWithChildren } from "react";
import Sidebar from "./Sidebar";
import Container from "./Container";

const Layout: React.FC<PropsWithChildren> = ({ children }) => {
    return (
        <div className="container-fluid">
            <div className="row">
                <Sidebar />
                <Container>
                    {children}
                </Container>
            </div>
        </div>
    )
}

export default Layout;