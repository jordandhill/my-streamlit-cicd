# Streamlit CI/CD Demo

Automatically deploys to Snowflake when you push to `main`.

## Setup GitHub Environment

1. Go to **Settings > Environments > New environment**
2. Name it `production`
3. (Optional) Enable **Required reviewers** for approval workflow
4. (Optional) Add **Deployment branch rule**: only `main`

## Setup GitHub Secrets

Add these secrets under the `production` environment (Settings > Environments > production > Add secret):

| Secret | Value |
|--------|-------|
| `SNOWFLAKE_ACCOUNT` | `SFSENORTHAMERICA-DEMO_JHILL` |
| `SNOWFLAKE_USER` | `JHILL` |
| `SNOWFLAKE_PRIVATE_KEY` | Contents of your private key file (see below) |
| `SNOWFLAKE_ROLE` | `ACCOUNTADMIN` |
| `SNOWFLAKE_WAREHOUSE` | `COMPUTE_G2_M` |
| `SNOWFLAKE_DATABASE` | `CICD_EXAMPLE` |
| `SNOWFLAKE_SCHEMA` | `PUBLIC` |

### Private Key Format

Copy the **entire contents** of your `.p8` private key file, including headers:

```
-----BEGIN PRIVATE KEY-----
MIIEvgIBADANBgkqhkiG9w0BAQEFAASC...
...
-----END PRIVATE KEY-----
```

## Usage

```bash
git add .
git commit -m "Update app"
git push origin main
```

The app auto-deploys to Snowflake within ~1 minute.
