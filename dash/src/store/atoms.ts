import { atom, computed, map, onMount, task } from "nanostores";
import { useStore } from "@nanostores/react";
import { APIData, AppManager, ViewMode } from "./types";
import { fetchData, sortByName } from "./utils";

const $data = map<APIData>({
    name: "Documents",
    documents: [],
    folders: [],
});
const $loading = atom<boolean>(false);
const $viewMode = atom<ViewMode>("list");

// derived state
const $title = computed($data, (data) => data.name);
const $folders = computed($data, (data) => sortByName(data.folders));
const $documents = computed($data, (data) => sortByName(data.documents));
const $items = computed([$folders, $documents], (folders, documents) => folders.length + documents.length);
const $empty = computed([$loading, $folders, $documents], (loading, folders, documents) => !loading && folders.length === 0 && documents.length === 0);

const $fetchData = async (id?: string) => {
    $loading.set(true);
    try {
        await task(async () => {
            const data = await fetchData(id);
            $data.set(data);
        });
    } finally {
        $loading.set(false);
    }
}

onMount($data, () => { $fetchData() });

export const useAppStore = (): AppManager => {
    return {
        loading: useStore($loading),
        title: useStore($title),
        documents: useStore($documents),
        folders: useStore($folders),
        viewMode: useStore($viewMode),
        items: useStore($items),
        empty: useStore($empty),
        fetchData: $fetchData,
        setViewMode: (viewMode: ViewMode) => $viewMode.set(viewMode),
    }
};
