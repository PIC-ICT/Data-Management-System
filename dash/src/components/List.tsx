import React from "react";
import { Document, Folder } from "../store/types";

interface ListProps {
    documents: Document[];
    folders: Folder[];
    onFolderClick: (folder: Folder) => void;
}

const List: React.FC<ListProps> = ({ documents, folders, onFolderClick }) => {
    return (
        <div className="list-group">
            {folders.map((folder) => (
                <div key={folder.id} className="list-group-item folder-item" onClick={() => onFolderClick(folder)}>
                    <div className="d-flex align-items-start">
                        <i className="bi bi-folder-fill text-warning me-3 fs-1"></i>
                        <div className="d-flex flex-column">
                            <span className="fw-medium">{folder.name}</span>
                            <small className="text-muted">
                                {folder.items} items
                            </small>
                        </div>
                    </div>
                </div>
            ))}
            {documents.map((document) => (
                <a
                    key={document.url}
                    href={document.url}
                    download
                    className="list-group-item file-item text-decoration-none text-dark"
                >
                    <div className="d-flex align-items-center">
                        <i className="bi bi-file-text me-2 fs-1"></i>
                        <span>{document.name}</span>
                    </div>
                </a>
            ))}
        </div>
    )
};

export default List;