import Layout from './components/Layout'
import List from './components/List';
import Grid from './components/Grid';
import Spinner from './components/Spinner';
import { useAppStore } from './store/atoms';
import { Folder } from './store/types';

function App() {
  const { documents, folders, loading, viewMode, fetchData, empty } = useAppStore();

  const onClick = (folder: Folder) => {
    console.log('onClick', folder);
    fetchData(folder.id);
  }

  if (empty) {
    return (
      <Layout>
        <div className="text-center py-5">
          <i className="bi bi-folder2-open display-1 text-muted"></i>
          <h3 className="mt-3 text-muted">No Documents Found</h3>
          <p className="text-muted">This folder is empty</p>
        </div>
      </Layout>
    );
  }


  return (
    <Layout>
      {loading ? <Spinner /> : (
        <>
          {viewMode === "list" ?
            <List documents={documents} folders={folders} onFolderClick={onClick} /> :
            <Grid documents={documents} folders={folders} onFolderClick={onClick} />}
        </>
      )}
    </Layout>
  )
}

export default App
