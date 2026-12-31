param location string = resourceGroup().location
param dbAdminGroupName string
param dbAdminGroupId string

resource sqlServer 'Microsoft.Sql/servers@2023-08-01' = {
  name: 'sql-rental-prod-cc'
  location: location
  properties: {
    minimalTlsVersion: '1.2'
    publicNetworkAccess: 'Disabled' // not reachable from the internet
    administrators: {
      administratorType: 'ActiveDirectory'
      azureADOnlyAuthentication: true // SQL passwords are switched off
      principalType: 'Group'
      login: dbAdminGroupName
      sid: dbAdminGroupId
      tenantId: tenant().tenantId
    }
  }
}
