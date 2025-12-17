import React from "react";
import { ViewMode } from "../store/types";
import { useAppStore } from "../store/atoms";

const Switcher: React.FC = () => {
    const { viewMode, setViewMode } = useAppStore();
    const checked = viewMode === "list";

    const onChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        const value = event.target.value as ViewMode;
        setViewMode(value);
    };

    return (
        <div className="btn-toolbar mb-2 mb-md-0">
            <div className="btn-group" role="group" aria-label="View toggle">
                <input type="radio" className="btn-check" name="view-mode" id="list-view" value="list" checked={checked} onChange={onChange} />
                <label className="btn btn-outline-secondary" htmlFor="list-view">
                    <i className="bi bi-list-ul"></i>
                </label>

                <input type="radio" className="btn-check" name="view-mode" id="grid-view" value="grid" checked={!checked} onChange={onChange} />
                <label className="btn btn-outline-secondary" htmlFor="grid-view">
                    <i className="bi bi-grid"></i>
                </label>
            </div>
        </div>
    )
};

export default Switcher;