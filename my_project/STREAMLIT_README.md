# Streamlit App for Databricks

This is a simple Streamlit application configured to deploy on Databricks using the `pawan_workspace_dataconnect_app` auth profile.

## Prerequisites

- Python 3.11+
- Databricks CLI configured with the auth profile `pawan_workspace_dataconnect_app`
- Databricks workspace access

## Project Structure

```
my_project/
├── src/
│   └── app.py                    # Main Streamlit application
├── resources/
│   └── my_project.app.yml        # Databricks app configuration
├── databricks.yml                # Databricks bundle configuration
├── pyproject.toml                # Python project configuration
└── .databricks/
    └── auth-profile.json         # Auth profile configuration
```

## Local Development

### 1. Install dependencies

```bash
cd my_project
pip install -e ".[dev]"
```

Or using uv:

```bash
uv pip install -e ".[dev]"
```

### 2. Run locally

```bash
streamlit run src/app.py
```

The app will be available at `http://localhost:8501`

## Deployment to Databricks

### 1. Authenticate with Databricks

Make sure your Databricks CLI is configured with the correct profile:

```bash
databricks auth login --profile pawan_workspace_dataconnect_app
```

### 2. Configure the Auth Profile in databricks.yml

Update your `databricks.yml` to use the auth profile:

```yaml
targets:
  dev:
    mode: development
    default: true
    workspace:
      host: https://dbc-c542a15f-437f.cloud.databricks.com
      profile: pawan_workspace_dataconnect_app
```

### 3. Deploy the bundle

```bash
databricks bundle deploy -t dev
```

### 4. Run the app

```bash
databricks bundle run streamlit_app -t dev
```

## Configuration Notes

### Auth Profile

The app is configured to use the `pawan_workspace_dataconnect_app` auth profile. Make sure this profile exists in your Databricks CLI configuration (typically at `~/.databrickscfg`).

Example `.databrickscfg` entry:

```ini
[pawan_workspace_dataconnect_app]
host = https://dbc-c542a15f-437f.cloud.databricks.com
token = YOUR_TOKEN_HERE
```

### App Configuration

The app configuration is in `resources/my_project.app.yml`. You'll need to:

1. **Update SQL Warehouse ID**: Replace `YOUR_SQL_WAREHOUSE_ID` with your actual SQL warehouse ID
2. Configure additional resources as needed

To find your SQL Warehouse ID:
- Go to your Databricks workspace
- Navigate to SQL Warehouses
- Click on your warehouse and copy the ID from the URL

## Features

The sample Streamlit app includes:

- 📊 **Data Display**: Shows a sample pandas DataFrame
- 📈 **Visualizations**: Bar chart visualization
- 🎮 **Interactive Elements**: Form inputs to add new data
- 🎨 **Modern UI**: Clean, responsive layout with columns

## Customization

Edit `src/app.py` to customize the app according to your needs. The current implementation demonstrates:

- Page configuration
- Sidebar content
- Column layouts
- Data visualization
- Interactive forms
- Custom styling

## Troubleshooting

### Common Issues

1. **Auth Error**: Make sure the profile `pawan_workspace_dataconnect_app` exists and is properly configured
2. **Missing Dependencies**: Run `pip install -e ".[dev]"` to install all dependencies
3. **SQL Warehouse ID**: Update the placeholder in `my_project.app.yml` with your actual warehouse ID

### Logs

Check Databricks workspace logs for deployment and runtime issues.

## Python Version

This project requires **Python 3.11** or higher as specified in `pyproject.toml`.

