export interface Document {
    name: string;
    url: string;
}

export interface Folder {
    id: string;
    name: string;
    items: number;
}

export interface APIData {
    name: string;
    documents: Document[];
    folders: Folder[];
}

export type ViewMode = "list" | "grid";

export interface AppState {
    data: APIData;
    viewMode: ViewMode;
    loading: boolean;
}

export interface AppManager {
    loading: boolean;
    empty: boolean;
    title: string;
    documents: Document[];
    folders: Folder[];
    viewMode: ViewMode;
    items: number;
    fetchData: (id?: string) => Promise<void>;
    setViewMode: (viewMode: ViewMode) => void;
}