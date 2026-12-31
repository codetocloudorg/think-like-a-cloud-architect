# Chapter 9: Delivery

## Listing 9.1: `deploy-production.yml`

A GitHub Actions workflow that deploys Bicep to Azure without storing a password. GitHub proves who it is with a token that lasts minutes.

It's kept in this folder, and not in `.github/workflows`, so that it doesn't run here.

**To use it in your own repository**

1. Copy it to `.github/workflows/deploy-production.yml`.
2. In Azure, create an identity for the pipeline and give it only the access it needs on the resource group.
3. Add a federated credential to that identity. Choose GitHub Actions, your repository, and the environment `production`. [GitHub's guide](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-azure) has the steps.
4. In GitHub, create an environment called `production`, and add three variables: `AZURE_CLIENT_ID`, `AZURE_TENANT_ID` and `AZURE_SUBSCRIPTION_ID`. They're identifiers and not secrets.
5. Replace each `FULL_COMMIT_SHA` with a real one. This prints the commit for an action's latest release:

   ```bash
   REPO=actions/checkout
   gh api "repos/$REPO/commits/$(gh api "repos/$REPO/releases/latest" --jq .tag_name)" --jq .sha
   ```

   Do the same for `azure/login`.
6. Change the resource group and the file paths to match yours.

**Watch for:** on GitHub Free, Pro and Team plans, required reviewers on an environment only work for public repositories.

## Listing 9.2: `map-queries.sh`

Two Azure Resource Graph queries. The first counts what you have, by type and place. The second lists subnets with no network security group. They only read.

**You need** the [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli), and an account with the **Reader** role on whatever you want to see.

```bash
az login
./map-queries.sh
```

The script adds the `resource-graph` extension to your Azure CLI if it isn't there.

**Watch for**

- You only see what your account can see. An empty answer might mean no access.
- Each query returns up to 1,000 rows. A bigger estate needs paging.
- Some subnets, such as the one for a VPN gateway, shouldn't have a network security group. Check before you "fix" one.
- The output describes your real environment. Don't paste it anywhere public.

## Listing 9.3: `map-prompt.md`

A prompt that asks an AI assistant to turn those answers into a map. Sign the assistant in with a Reader account, never your administrator account, and have a person check the result.

## Read more

- [Resource Graph with the Azure CLI](https://learn.microsoft.com/en-us/azure/governance/resource-graph/first-query-azurecli)
- [GitHub's secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)
