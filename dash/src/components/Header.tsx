import React from "react";
import Switcher from "./Switcher";
import { useAppStore } from "../store/atoms";

const Header: React.FC = () => {
    const { title, items } = useAppStore();
    return (
        <div className="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
            <div className="d-flex align-items-center">
                <h1 className="h2 me-3">{title}</h1>
                <small className="text-muted">
                    {items} items
                </small>
            </div>
            <Switcher />
        </div>
    );
};

export default Header;