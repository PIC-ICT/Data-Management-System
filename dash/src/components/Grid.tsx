import React from "react";
import { Document, Folder } from "../store/types";

interface GridProps {
    documents: Document[];
    folders: Folder[];
    onFolderClick: (folder: Folder) => void;
}

const Grid: React.FC<GridProps> = ({ documents, folders, onFolderClick }) => {
    return (
        <div>
            <div className="row row-cols-4 g-2">
                {folders.map((folder) => (
                    <div key={folder.id} className="col">
                        <div className="d-flex align-items-start p-1 rounded hover-effect"
                            style={{ cursor: 'pointer' }}
                            onMouseEnter={e => e.currentTarget.classList.add('bg-light')}
                            onMouseLeave={e => e.currentTarget.classList.remove('bg-light')}
                            onClick={() => onFolderClick(folder)}
                        >
                            <i className="bi bi-folder-fill text-warning me-2 fs-1"></i>
                            <div className="d-flex flex-column text-start">
                                <span className="fw-medium">{folder.name}</span>
                                <small className="text-muted">
                                    {folder.items} items
                                </small>
                            </div>
                        </div>
                    </div>
                ))}
                {documents.map((document) => (
                    <div key={document.url} className="col">
                        <div className="d-flex align-items-center p-1 rounded hover-effect"
                            onMouseEnter={e => e.currentTarget.classList.add('bg-light')}
                            onMouseLeave={e => e.currentTarget.classList.remove('bg-light')}
                        >
                            <a
                                href={document.url}
                                download
                                className="text-decoration-none text-dark d-flex align-items-center"
                                style={{ cursor: 'pointer' }}
                            >
                                <i className="bi bi-file-earmark-text-fill me-2 fs-1"></i>
                                <span>{document.name}</span>
                            </a>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    )
};

export default Grid;