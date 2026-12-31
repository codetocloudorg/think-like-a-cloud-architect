# Chapter 4: Identity and network

## Listing 4.1: `main.bicep`

Creates an Azure SQL logical server that accepts only Microsoft Entra sign-ins and can't be reached from the public internet. Two settings do the work:

- `azureADOnlyAuthentication: true` switches SQL passwords off.
- `publicNetworkAccess: 'Disabled'` closes the public address.

It creates the server only. There's no database, no private endpoint and no network, so nothing can connect to it yet.

**You need**

- An Azure subscription for testing, and permission to create resources in it
- The [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
- A Microsoft Entra group for the database administrators, with its name and object ID

**Change this first:** the server name, `sql-rental-prod-cc`. Server names are unique across the whole of Azure, so the one in the book may be taken.

**To try it**

```bash
az login
az group create --name rg-book-test --location canadacentral

# Find the group's object ID
az ad group show --group "YOUR GROUP NAME" --query id --output tsv

# See what would change, without changing it
az deployment group what-if --resource-group rg-book-test --template-file main.bicep \
  --parameters dbAdminGroupName="YOUR GROUP NAME" dbAdminGroupId="YOUR GROUP ID"

# Create it
az deployment group create --resource-group rg-book-test --template-file main.bicep \
  --parameters dbAdminGroupName="YOUR GROUP NAME" dbAdminGroupId="YOUR GROUP ID"
```

**To clean up.** This deletes everything in the group, so check the name first.

```bash
az group delete --name rg-book-test
```

**Watch for:** a private endpoint doesn't close the public address by itself. You need both settings.

## Read more

- [Microsoft Entra-only authentication](https://learn.microsoft.com/en-us/azure/azure-sql/database/authentication-azure-ad-only-authentication)
- [Azure SQL connectivity settings](https://learn.microsoft.com/en-us/azure/azure-sql/database/connectivity-settings)
