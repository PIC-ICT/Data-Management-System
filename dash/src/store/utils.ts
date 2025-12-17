import { APIData, Document } from "./types";

const LIVE_API = import.meta.env.VITE_LIVE_API;
const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

type Named = { name: string };

const compare = (a: Named, b: Named) => a.name.localeCompare(b.name);

export const sortByName = <T extends Named>(items: T[]) => items.sort(compare);

const fetchAPIData = async (id?: string): Promise<APIData> => {
    const url = API_URL + "/api/v4/cabinets/public/?pk=" + (id || "0");
    const response = await fetch(url, {
        headers: {
            "Content-Type": "application/json",
        },
    });
    const data = await response.json() as APIData;
    return {
        ...data,
        documents: data.documents.map(
            (doc: Document) => doc.url ? { ...doc, url: `${API_URL}${doc.url}` } : doc
        ),
    }
};

const fetchDummyData = async (id?: string): Promise<APIData> => {
    // Simulate network latency
    await new Promise(resolve => setTimeout(resolve, 500));
    const data: APIData = {
        name: "Documents",
        documents: [
            {
                name: "Document 1",
                url: "https://example.com/document1.pdf",
            },
            {
                name: "Document 2",
                url: "https://example.com/document2.pdf",
            },
            {
                name: "Document 3",
                url: "https://example.com/document3.pdf",
            },
        ],
        folders: [
            {
                id: "1",
                name: "Folder 1",
                items: 18
            },
            {
                id: "2",
                name: "Folder 2",
                items: 23
            },

        ],
    }

    const folderName = data.folders.find(folder => folder.id === id)?.name;
    return folderName ? { ...data, name: folderName } : data;
}

export const fetchData = LIVE_API ? fetchAPIData : fetchDummyData;