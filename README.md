# Streamlit CI/CD Demo

Automatically deploys to Snowflake when you push to `main`.

## Setup GitHub Secrets

Add these secrets in your GitHub repo (Settings > Secrets > Actions):

| Secret | Value |
|--------|-------|
| `SNOWFLAKE_ACCOUNT` | `SFSENORTHAMERICA-DEMO_JHILL` |
| `SNOWFLAKE_USER` | `JHILL` |
| `SNOWFLAKE_PASSWORD` | Your password |
| `SNOWFLAKE_ROLE` | `ACCOUNTADMIN` |
| `SNOWFLAKE_WAREHOUSE` | `COMPUTE_G2_M` |
| `SNOWFLAKE_DATABASE` | `CICD_EXAMPLE` |
| `SNOWFLAKE_SCHEMA` | `PUBLIC` |

## Usage

```bash
git add .
git commit -m "Update app"
git push origin main
```

The app auto-deploys to Snowflake within ~1 minute.
