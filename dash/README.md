# Dashboard

This folder contains a Vite app for the public dashboard.

## Running the dashboard

To run the dashboard app execute the following commands.

```bash
cd path/to/mayan-edms/dash
npm install
npm run dev
```

Then visit the url displayed in your terminal. Running the dashboard in this manner does not require the backend to be running. It just uses dummy data.

## Building Artifacts

First, copy or rename the file `dash/.env.sample` to `dash/.env` and set the correct values for the environment variables. Then build the app by running `npm run build`.

This will compile the app and store the final artifacts in `dash/dist`.

## Copy Artifacts

Execute the following commands to copy the artifacts into the relevant directories.

```bash
mkdir -p mayan/apps/appearance/static/appearance/dash
mkdir -p mayan/apps/appearance/templates/appearance/dash
mv dash/dist/* mayan/apps/appearance/templates/appearance/dash/
mv dash/dist/index.html mayan/apps/appearance/templates/appearance/dash/
```

## Next Steps

Update links to static artifacts using Django synthax, i.e. add `{% load static %}` in the copied `index.html` file and then use `{% static 'path/to/artifact' %}` to load the artifacts.